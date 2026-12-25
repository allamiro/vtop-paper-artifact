#!/usr/bin/env python3
"""Recompute every v0.11.1 number in research/analysis/v0111/summary.json from the run files, independently of
analyze.py (no import of it), and check the regenerated tables (decision D18).

C48 (2026-11-23): copy of verify_v0110_data.py for the v0.11.1 set (v0.11.0 + #932, the paper's build).
C49 (2026-11-23, D18 paper edit): every literal is now the v0.11.1 value (the v0.10.4 value is kept in the label as
"(v0.10.4: x)"); each was confirmed by the recomputation from the run files that precedes it. The section
"manuscript" checks the numbers of both paper versions (12p paper/, 10p paper/tnsm-10page/) and their
supplements against the recomputed values, that no v0.10.4 number or claim is left outside comments, and that the
installed tables equal analysis/v0111/tables.

  VERIFY_COLLECT=1 research/.venv/bin/python research/analysis/scripts/verify_v0111_data.py [--skip-repro]

Sources: experiments/*/results/<V0111_DATE>-v0111-* (trials.jsonl, runs.jsonl, batches.csv; raw/ engine logs for batch
sizes when present), the v0.7.0-era RQ4 baseline trials, rq5-cloud cost and WAN runs.jsonl, the E-RQ5-TAMPER
cases.jsonl (AWS run and three local runs), the E-RQ5-SCALE hosts' host.json/engines.jsonl with schedule.json and steps.csv,
the E-RQ5-PERF runs.jsonl with the observer series (series/*.json.gz) and latency samples of both legs,
state-machine/results/20261120-v010-sweep*.json. Bootstraps are re-implemented here with the algorithms and seeds
the pipeline documents (data-seeded percentile bootstrap for local results; fixed-seed ci/pct_ci for the cloud).
The last check re-runs `analyze.py --set v070` into a scratch directory and compares the submitted summary.json
byte for byte (skip with --skip-repro).
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import statistics
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
RES = ROOT / "research"
EXP = RES / "experiments"
# D18: filled in at tag time (repin.sh --apply writes BUILD and V0111_DATE; cloud folders by hand, step E1).
V0111_DATE = "20261123"
BUILD = "a7b4491"       # first 7 hex of the v0.11.1 tag commit
VERSION = "0.11.1"
if "PLACEHOLDER" in BUILD:
    raise SystemExit("verify_v0111_data.py: BUILD is a placeholder; run research/experiments/repin.sh --apply first")
_left = [ln.strip() for ln in Path(__file__).read_text().splitlines() if ("PLACEHOLDER" + "-") in ln]
if _left:
    raise SystemExit("verify_v0111_data.py: fill in the cloud result folders first (REPIN-v0110.md step E1):\n  "
                     + "\n  ".join(_left))
S = json.loads((RES / "analysis/v0111/summary.json").read_text())
TAB = RES / "analysis/v0111/tables"
checks: list[str] = []


FAILED: list[str] = []
COLLECT = __import__("os").environ.get("VERIFY_COLLECT") == "1"  # list every failing check instead of stopping


def require(cond, label):
    if not cond:
        if COLLECT:
            FAILED.append(label)
            return
        raise AssertionError(label)
    checks.append(label)


def jl(p: Path):
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]


def close(a, b, tol=1e-9):
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(close(x, y, tol) for x, y in zip(a, b))
    if a is None or b is None:
        return a is b
    if isinstance(a, float) and np.isnan(a):
        return isinstance(b, float) and np.isnan(b)
    return abs(float(a) - float(b)) <= tol


# ---- bootstraps (re-implemented) -------------------------------------------------------------------------------
def bmed(x, n=10000):
    """Percentile bootstrap of the median, RNG seeded from the sample bytes (analysis convention since the C7 audit)."""
    x = np.asarray(x, dtype=float)
    if len(x) == 0:
        return [np.nan] * 3
    if len(x) == 1:
        return [x[0]] * 3
    seed = int.from_bytes(hashlib.sha256(np.ascontiguousarray(x).tobytes()).digest()[:8], "little")
    meds = np.median(x[np.random.default_rng([20261110, seed]).integers(0, len(x), size=(n, len(x)))], axis=1)
    return [float(np.median(x)), float(np.percentile(meds, 2.5)), float(np.percentile(meds, 97.5))]


def bdrop(base, x, n=10000):
    base, x = np.asarray(base, dtype=float), np.asarray(x, dtype=float)
    seed = int.from_bytes(hashlib.sha256(np.ascontiguousarray(np.concatenate([base, x])).tobytes()).digest()[:8], "little")
    rng = np.random.default_rng([20261111, seed])
    mb = np.median(base[rng.integers(0, len(base), size=(n, len(base)))], axis=1)
    mx = np.median(x[rng.integers(0, len(x), size=(n, len(x)))], axis=1)
    d = (mb - mx) / mb * 100
    pt = (np.median(base) - np.median(x)) / np.median(base) * 100
    return [round(float(pt), 1), round(float(np.percentile(d, 2.5)), 1), round(float(np.percentile(d, 97.5)), 1)]


def fci(values, seed, other=None, B=10_000):
    """Fixed-seed percentile bootstrap of a median (or of a difference of medians), rounded to 4 places."""
    x = np.asarray(values, dtype=float)
    rng = np.random.default_rng(seed)
    xs = np.median(x[rng.integers(0, len(x), (B, len(x)))], axis=1)
    if other is None:
        samples, center = xs, float(np.median(x))
    else:
        y = np.asarray(other, dtype=float)
        ys = np.median(y[rng.integers(0, len(y), (B, len(y)))], axis=1)
        samples, center = xs - ys, float(np.median(x) - np.median(y))
    return [round(center, 4), round(float(np.quantile(samples, 0.025)), 4), round(float(np.quantile(samples, 0.975)), 4)]


def fpct(values, baseline, seed, B=10_000):
    x, y = np.asarray(values, dtype=float), np.asarray(baseline, dtype=float)
    rng = np.random.default_rng(seed)
    xs = np.median(x[rng.integers(0, len(x), (B, len(x)))], axis=1)
    ys = np.median(y[rng.integers(0, len(y), (B, len(y)))], axis=1)
    samples = 100 * (xs - ys) / ys
    center = 100 * (float(np.median(x)) - float(np.median(y))) / float(np.median(y))
    return [round(center, 4), round(float(np.quantile(samples, 0.025)), 4), round(float(np.quantile(samples, 0.975)), 4)]


# ============================================================================== build
D = {k: EXP / v for k, v in {
    "crash": f"rq1-source-safety/results/{V0111_DATE}-v0111-crash", "kafka": f"rq1-source-safety/results/{V0111_DATE}-v0111-kafka",
    "tamper": f"rq2-corruption-recovery/results/{V0111_DATE}-v0111-tamper",
    "norecheck": f"rq2-corruption-recovery/results/{V0111_DATE}-v0111-norecheck",
    "cost": f"rq3-cost-ablation/results/{V0111_DATE}-v0111-cost", "cost_run": f"rq3-cost-ablation/results/{V0111_DATE}-v0111-cost-run",
    "rq4": f"rq4-baselines/results/{V0111_DATE}-v0111-rq4", "rq4_v070": "rq4-baselines/results/20261111-v070-rq4",
    "vector": "rq4-baselines/results/20261111-rq4-vector", "fluentbit": "rq4-baselines/results/20261111-rq4-fluentbit"}.items()}
COST = [EXP / "rq5-cloud/cost/results/20261123T075141Z-i-08103b83185393821",
        EXP / "rq5-cloud/cost/results/20261123T075039Z-i-06644037c778e9a0d"]
WAN = [EXP / "rq5-cloud/wan/results" / n for n in (
    "20261123T074916Z-eu-west-1-i-03de76bd4b8797cbb", "20261123T074941Z-ap-southeast-2-i-0e63d1b13f132a752",
    "20261123T074959Z-sa-east-1-i-0de275e3cd32cbd68", "20261123T075022Z-ap-northeast-1-i-083503a3aaeff4a1a")]

for k in ("crash", "kafka", "tamper", "norecheck", "cost", "cost_run", "rq4"):
    require(json.loads((D[k] / "run.json").read_text())["vtop_commit"] == BUILD, f"build: {k} ran vtop-engine {BUILD}")
require(len({json.loads(p.read_text())["vtop_commit"] for p in EXP.glob(f"*/results/{V0111_DATE}-v0111-*/run.json")}) == 1,
        f"build: every {V0111_DATE}-v0111-* run.json names one engine commit")
for d in COST + WAN:
    require(json.loads((d / "run.json").read_text())["vtop"]["commit"].startswith(BUILD), f"build: cloud {d.name} ran {BUILD}")
require(S["vtop_commit"] == BUILD and S["result_set"] == "v0111", f"summary: result set v0111, engine {BUILD}")
require(json.loads((D["rq4_v070"] / "run.json").read_text())["vtop_commit"] == "6c8f386",
        "RQ4 baselines come from the v0.7.0-era run (sinks not re-run); only its Confluent rows are used")

# ============================================================================== RQ1 crash + Kafka
crash = jl(D["crash"] / "trials.jsonl")
kafka = jl(D["kafka"] / "trials.jsonl")
for r in kafka:
    r["lost_bytes"] = r["lost_records"]
by = defaultdict(list)
for r in crash + kafka:
    by[r["scenario"]].append(r)
SC = S["rq1_crash"]
require(sorted(SC) == sorted(by), "RQ1: same six scenarios as v0.7.0 (file-mix, spool-mix, power-loss, hdfs, 2x Kafka)")
for s, rs in by.items():
    c = SC[s]
    dup = [r["duplicate_objects"] for r in rs]
    amp = [r["replay_amplification"] * 100 for r in rs]
    firsts = [e["first_commit_s"] for r in rs for e in r["events"] if e.get("first_commit_s") is not None and e["life"] > 0]
    ok = (c["trials"] == len(rs) and c["kills"] == sum(r["kills"] for r in rs)
          and c["unsafe_commits"] == sum(r["unsafe_commits_at_crash"] + r["unsafe_commits_final"] for r in rs)
          and c["complete_trials"] == sum(r["complete"] for r in rs)
          and c["unarchived_at_end_uncommitted"] == sum(r["lost_bytes"] for r in rs)
          and c["bad_objects"] == sum(r["bad_objects_final"] for r in rs)
          and close(c["dup_objects_median_ci"], bmed(dup)) and c["dup_objects_max"] == max(dup)
          and close(c["replay_amp_pct_median_ci"], bmed(amp)) and close(c["first_commit_after_restart_s_median_ci"], bmed(firsts))
          and c["manifest_start_understated"] == sum(r["manifest_start_understated"] for r in rs)
          and c["manifests"] == sum(r["manifests"] for r in rs)
          and c["outages"] == sum(1 for r in rs for e in r["events"] if e["outage"])
          and c["wal_deleted"] == sum(1 for r in rs for e in r["events"] if e.get("wal_deleted")))
    require(ok, f"RQ1 {s}: trials, kills, unsafe, complete, duplicates [CI], amplification, manifests recomputed")
tot = lambda k: sum(v[k] for v in SC.values())  # noqa: E731
require(tot("trials") == 49 and tot("kills") == 308 and tot("unsafe_commits") == 0 and tot("complete_trials") == 49,
        "RQ1 totals: 49 trials, 308 kills, 0 unsafe, 49/49 complete (v0.10.4: 323 kills)")
require(sum(SC[s]["kills"] for s in ("file-mix", "spool-mix", "power-loss", "hdfs")) == 266
        and sum(SC[s]["trials"] for s in ("file-mix", "spool-mix", "power-loss", "hdfs")) == 35,
        "RQ1 file/spool/power-loss/HDFS: 35 trials, 266 kills (v0.10.4: 278)")
require(SC["kafka-ssh-p1"]["trials"] + SC["kafka-hdfs-p4"]["trials"] == 14
        and SC["kafka-ssh-p1"]["kills"] + SC["kafka-hdfs-p4"]["kills"] == 42
        and SC["kafka-ssh-p1"]["complete_trials"] + SC["kafka-hdfs-p4"]["complete_trials"] == 14,
        "RQ1 Kafka: 14 trials, 42 kills (v0.10.4: 45), 14/14 complete (no stall; a trial stops killing once drained)")
require(tot("outages") == 39, "RQ1: 39 storage or broker outages (v0.10.4: 47)")
require(tot("unarchived_at_end_uncommitted") == 0 and tot("bad_objects") == 0, "RQ1: nothing unarchived, no bad object")
require(all(max(r["duplicate_objects"] for r in rs) == 0 for rs in by.values())
        and sum(r.get("duplicate_bytes", 0) for r in crash) == 0, "RQ1: 0 duplicate objects in every trial (incl. power loss)")
require(tot("manifest_start_understated") == 0 and tot("manifests") == 6027,
        "RQ1: 0 of 6,027 manifests understate their start (#622 fixed; v0.10.4: 5,825)")
cuts = [e["power_cut"] for r in by["power-loss"] for e in r["events"] if e.get("power_cut")]
pl = SC["power-loss"]
require(len(cuts) == 80 == pl["power_cuts"] and tot("wal_deleted") == 0,
        "RQ1 power loss: 80 emulations, all WAL truncations (no whole-WAL deletion)")
require(sum(1 for c in cuts if c["dropped_commits"] > 0) == pl["power_cuts_dropping_commits"] == 53
        and sum(c["dropped_commits"] for c in cuts) == pl["power_cut_dropped_commits_total"] == 467
        and sum(1 for c in cuts if c["wal_bytes"] == 0) == pl["power_cuts_empty_wal"] == 0,
        "RQ1 power loss: 53 of 80 cuts dropped ledger commits (467 in all); none found an empty WAL (v0.10.4: 47, 408, 1)")
require(close(pl["dup_objects_median_ci"], [0, 0, 0]) and close(pl["replay_amp_pct_median_ci"], [0, 0, 0]),
        "RQ1 power loss: median 0 duplicate objects [0, 0], 0% replayed bytes")
kd = [r["final_drain_s"] for r in kafka]
kdh = [r["final_drain_s"] for r in kafka if r["scenario"] == "kafka-hdfs-p4"]
require(round(statistics.median(kd), 1) == 0.0 and all(r["final_drain_s"] < 0.02 for r in kafka if r["scenario"] == "kafka-ssh-p1")
        and all(r["kills"] < 4 for r in kafka if r["scenario"] == "kafka-ssh-p1") and [round(min(kdh), 1), round(max(kdh), 1)] == [4.2, 12.1],
        "RQ1 Kafka: median final drain 0.0 s (every SSH trial drained within 2-3 lives, < 0.02 s; HDFS 4.2-12.1 s) (v0.10.4: HDFS 6.4-13.5 s)")

# ============================================================================== RQ2
tam = jl(D["tamper"] / "trials.jsonl")
cells = defaultdict(lambda: [0, 0, 0])
for r in tam:
    c = cells[(r["mutation"], r["variant"])]
    c[0] += r["outcome"] == "detected"; c[1] += 1; c[2] += r["archive_complete"]
ok = all(S["rq2"]["cells"][m][v] == {"detected": d, "trials": n, "archive_complete_after": a}
         for (m, v), (d, n, a) in cells.items())
require(ok and len(tam) == S["rq2"]["trials"] == 108, "RQ2: 108 trials; every mutation x variant cell recomputed")
strong = sum(cells[(f"M{i}", v)][0] for i in range(1, 9) for v in ("strong", "strong+mac"))
require(strong == 64 and sum(cells[(f"M{i}", v)][1] for i in range(1, 9) for v in ("strong", "strong+mac")) == 64,
        "RQ2: strong and strong+MAC refused 64/64 mutations")
require(cells[("M1", "size-only")][:2] == [0, 4], "RQ2: size-only accepted the same-size byte flip in 4/4 trials")
require(all(cells[(f"M{i}", "size-only")][0] == 4 for i in range(2, 9)), "RQ2: size-only caught M2-M8 (28/28)")
require(all(cells[("M0", v)][0] == 0 for v in ("strong", "strong+mac", "size-only")), "RQ2: controls never flagged")
uns = [r for r in tam if r["unsafe_commit"]]
require(len(uns) == 4 == S["rq2"]["unsafe_commits"] and all(r["mutation"] == "M1" and r["variant"] == "size-only" for r in uns),
        "RQ2: 4 unsafe commits, all size-only M1")
require(all(r["archive_complete"] for r in tam if r["variant"] != "size-only" or r["mutation"] != "M1"),
        "RQ2: every archive complete after recovery except the size-only bit flips")
nr = jl(D["norecheck"] / "trials.jsonl")
mut = [r for r in nr if r["mutation"] != "M0"]
N = S["rq2_norecheck"]
require(len(mut) == 32 == N["mutations"] and sum(r["outcome"] == "accepted" for r in mut) == 32 == N["mutations_accepted"],
        "RQ2 ablation: 32/32 mutations accepted with the restart re-check disabled")
ub = {m: sum(bool(r["unsafe_commit"]) for r in mut if r["mutation"] == m) for m in sorted({r["mutation"] for r in mut})}
require(sum(ub.values()) == 24 == N["unsafe_commits"] and ub == N["unsafe_by_mutation"] and ub["M5"] == ub["M6"] == 0,
        "RQ2 ablation: 24 unsafe commits (M1-M4, M7, M8; none for M5, M6)")
require(json.loads((D["norecheck"] / "run.json").read_text())["ablation_engine_sha256"] == N["patched_source_sha256"],
        "RQ2 ablation: patched engine hash recorded")

# ============================================================================== RQ3 local
runs = jl(D["cost"] / "runs.jsonl")
rm = [r for r in jl(D["cost_run"] / "runs.jsonl") if r.get("drained")]
require(len(rm) == 190 and S["rq3_throughput_source"] == "vtopctl run (continuous)", "RQ3: 190 drained run-mode runs")
tput, cpu, rss = defaultdict(list), defaultdict(list), defaultdict(list)
for r in rm:
    k = (r["dataset"], r["variant"])
    tput[k].append(r["mib_per_s"]); cpu[k].append(r["cpu_s"] / (r["bytes"] / 2**30)); rss[k].append(r["max_rss_mib"])
Q = S["rq3"]
ok = all(close(Q["throughput_mib_s"]["|".join(k)], bmed(v)) and close(Q["cpu_s_per_gib"]["|".join(k)], bmed(cpu[k]))
         and close(Q["max_rss_mib"]["|".join(k)], bmed(rss[k])) for k, v in tput.items())
require(ok and len(Q["throughput_mib_s"]) == len(tput), "RQ3: every throughput, CPU s/GiB and RSS median [CI] recomputed")
V = ["size-only", "sha256", "blake3", "sha256+mac", "sha256-nocomp"]
DS = ["ssh", "bgl", "hdfs"]
require(all(Q["throughput_drop_vs_size_only_pct"][d][v] == round((bmed(tput[(d, "size-only")])[0] - bmed(tput[(d, v)])[0])
                                                                 / bmed(tput[(d, "size-only")])[0] * 100, 1)
            for d in DS for v in V), "RQ3: drop vs size-only recomputed for every cell")
require(all(close(Q["throughput_drop_vs_size_only_ci"][d][v], bdrop(tput[(d, "size-only")], tput[(d, v)]))
            for d in DS for v in V if v != "size-only"), "RQ3: CI on every drop (difference of medians) recomputed")
require(all(close(Q["mac_drop_vs_sha256_ci"][d], bdrop(tput[(d, "sha256")], tput[(d, "sha256+mac")])) for d in DS),
        "RQ3: MAC vs SHA-256 CI recomputed")
ci = Q["throughput_drop_vs_size_only_ci"]
comp = ["sha256", "blake3", "sha256+mac"]
require(all(ci[d][v][1] > 0 for d in ("bgl", "hdfs") for v in comp) and all(ci["ssh"][v][1] <= 0 for v in comp),
        "RQ3: compressed drop resolved on BGL and HDFS for every variant, on SSH for none (v0.10.4: every dataset)")
drops = [ci[d][v][0] for d in DS for v in comp]
require(min(drops) == 6.7 and max(drops) == 16.9
        and [min(ci[d][v][0] for d in ("bgl", "hdfs") for v in comp), max(ci[d][v][0] for d in ("bgl", "hdfs") for v in comp)] == [6.7, 10.2],
        "RQ3: compressed drops 6.7-16.9% (resolved BGL/HDFS 6.7-10.2%; v0.10.4: 6.9-11.1%)")
require([ci[d]["sha256-nocomp"][0] for d in DS] == [1.7, 8.8, 10.1] and all(ci[d]["sha256-nocomp"][1] > 0 for d in ("bgl", "hdfs"))
        and ci["ssh"]["sha256-nocomp"][1] <= 0,
        "RQ3: uncompressed drops 1.7 (SSH, unresolved), 8.8 (BGL), 10.1% (HDFS) (#932; v0.10.4: 23.5/18.2/19.6, v0.11.0: 25.3/48.8/52.6)")
require(all(c[1] <= 0 <= c[2] for c in Q["mac_drop_vs_sha256_ci"].values()), "RQ3: MAC vs SHA-256 unresolved on every dataset")
stages = ["compress_ms", "checksum_ms", "object_upload_ms", "manifest_upload_ms", "verify_ms", "commit_ms", "state_write_ms"]
agg, ratio, bsz = defaultdict(lambda: defaultdict(list)), defaultdict(list), defaultdict(list)
with open(D["cost"] / "batches.csv") as fh:
    for row in csv.DictReader(fh):
        bsz[row["batch_mib"]].append(int(row["uncompressed_bytes"]))
        if row["batch_mib"] != "16" or "batch" in row["variant"]:
            continue
        for st in stages:
            agg[(row["dataset"], row["variant"])][st].append(float(row[st] or 0))
        if row["variant"] != "sha256-nocomp":
            ratio[row["dataset"]].append(int(row["uncompressed_bytes"]) / int(row["compressed_bytes"]))
require(Q["compression_ratio_median"] == {d: round(float(np.median(ratio[d])), 1) for d in DS}
        and min(Q["compression_ratio_median"].values()) == 10.3 and max(Q["compression_ratio_median"].values()) == 14.3,
        "RQ3: zstd ratio per 16 MiB batch 10.3-14.3x recomputed")
require(all(close(Q["stage_mean_ms_per_batch"][f"{d}|{v}"][st], float(np.mean(agg[(d, v)][st])))
            for d in DS for v in V for st in stages), "RQ3: per-stage mean ms per 16 MiB batch recomputed")
cv = [np.mean(agg[(d, v)]["checksum_ms"]) + np.mean(agg[(d, v)]["verify_ms"]) for d in DS for v in comp]
cm = [np.mean(agg[(d, v)]["compress_ms"]) for d in DS for v in V[:4]]
nc = [np.mean(agg[(d, "sha256-nocomp")]["checksum_ms"]) + np.mean(agg[(d, "sha256-nocomp")]["verify_ms"]) for d in DS]
require((round(min(cv), 1), round(max(cv), 1), round(min(cm), 1), round(max(cm), 1), round(min(nc), 1), round(max(nc), 1))
        == (0.0, 1.2, 13.5, 20.2, 10.5, 12.0),
        "RQ3 stages: checksum+verify 0.0-1.2 ms compressed, 10.5-12.0 ms uncompressed; compression 13.5-20.2 ms (v0.10.4: 0.0-0.7, 11.0-12.0, 13.0-18.8)")
ou = [np.mean(agg[(d, v)]["object_upload_ms"]) for d in DS for v in V]
mu = [np.mean(agg[(d, v)]["manifest_upload_ms"]) for d in DS for v in V]
require([round(min(ou), 1), round(max(ou), 1), round(min(mu), 1), round(max(mu), 1)] == [7.9, 12.8, 5.9, 9.8],
        f"RQ3 stages: localfs object upload {min(ou):.1f}-{max(ou):.1f} ms, manifest upload {min(mu):.1f}-{max(mu):.1f} ms "
        "per batch (fsync of file and directory since #827; 0.0 ms on v0.10.2; v0.10.4: 10.2-20.3, 7.2-10.7 ms)")
Brun = [r for r in rm if "batch" in r["variant"]]
sizes = sorted({r["batch_mib"] for r in Brun})
for d in ("bgl", "hdfs"):
    require(all(close(Q["batch_sweep"]["datasets"][d][str(s)], bmed([r["mib_per_s"] for r in Brun
                                                                     if r["dataset"] == d and r["batch_mib"] == s]))
                for s in sizes), f"RQ3 batch sweep {d.upper()}: median throughput [CI] per batch size recomputed")
bw = Q["batch_sweep"]["datasets"]["bgl"]
require(round(bw["1"][0]) == 48 and round(bw["64"][0]) == 476, "RQ3 batch sweep: BGL 48 -> 476 MiB/s from 1 to 64 MiB (v0.10.4: 37 -> 311)")
Bp = [r for r in runs if "batch" in r["variant"]]
mo = {str(s): bmed([r["manifest_bytes"] / r["compressed_bytes"] * 100 for r in Bp if r["batch_mib"] == s]) for s in sizes}
require(all(close(Q["batch_sweep"]["manifest_overhead_pct"][k], v) for k, v in mo.items()),
        "RQ3: manifest bytes per stored bytes per batch size recomputed")

# ============================================================================== X1 batch sizes
BS = S["batch_sizes"]
for k, e in BS["run_mode_local"].items():
    d, mib = k.split("|")
    rs = [r for r in jl(D["cost_run"] / "runs.jsonl") if r["dataset"] == d and r["batch_mib"] == int(mib)]
    n = {r["states"]["source_committed"] for r in rs}
    means = {round(r["bytes"] / r["states"]["source_committed"] / 2**20, 2) for r in rs}
    need = {-(-r["bytes"] // (int(mib) * 2**20)) for r in rs}
    require(sorted(n) == e["committed_batches"] and sorted(means) == e["mean_mib"] and n == need
            and max(means) <= int(mib), f"X1 run mode {k}: mean {max(means)} MiB <= setting; batch count = ceil(bytes/setting)")
require(all(max(v) <= int(k) * 2**20 for k, v in bsz.items())
        and all(BS["process_once_local"][k]["over_setting"] == 0 and BS["process_once_local"][k]["batches"] == len(v)
                for k, v in bsz.items()), "X1 process-once: no batch above its setting (1/4/16/64 MiB)")


def scan_logs(result_dir: Path, prefix=None):
    out = {}
    for tdir in sorted(p for p in (result_dir / "raw").iterdir() if p.is_dir()):
        if prefix and not tdir.name.startswith(prefix):
            continue
        mb = int(re.search(r"max_bytes:\s*(\d+)", (tdir / "config.yaml").read_text()).group(1))
        g = out.setdefault(re.sub(r"-t\d+(-\d+)?$", "", tdir.name), {"mb": mb, "b": {}})
        for lf in tdir.rglob("*.jsonl"):
            for line in lf.read_text(errors="replace").splitlines():
                if '"batch_metrics"' in line:
                    f = json.loads(line)["fields"]
                    g["b"][f["batch_id"]] = f["uncompressed_bytes"]
    return out


for key, d, pre in (("crash", D["crash"], None), ("kafka_rq1", D["kafka"], None), ("kafka_rq4_vtop", D["rq4"], "vtop-")):
    if not (d / "raw").is_dir():
        checks.append(f"X1 {key}: raw/ not present on this machine, not re-scanned")
        continue
    sc = scan_logs(d, pre)
    ok = all(BS[key][s]["batches"] == len(g["b"]) and BS[key][s]["max_bytes"] == g["mb"]
             and close(BS[key][s]["max_mib"], round(max(g["b"].values()) / 2**20, 3))
             and BS[key][s]["batches_over_setting"] == sum(v > g["mb"] for v in g["b"].values()) for s, g in sc.items())
    require(ok and sorted(sc) == sorted(BS[key]), f"X1 {key}: per-batch sizes re-scanned from engine logs")
require(all(e["batches_over_setting"] == 0 for e in BS["crash"].values()), "X1 files/spools/HDFS: no batch above max_bytes")
kmax = max(e["max_over_setting"] for k in ("kafka_rq1", "kafka_rq4_vtop") for e in BS[k].values())
require(kmax <= 1.01, f"X1 Kafka: largest batch {kmax:.3f}x max_bytes (v0.7.0: up to 2x)")
cl = [r["ledger"] for d in COST for r in jl(d / "runs.jsonl")]
require(max(x["batch_uncompressed_max"] for x in cl) <= 2**24 and sum(x["batches_over_max_bytes"] for x in cl) == 0
        and BS["cloud_cost"]["max_batch_uncompressed_bytes"] == max(x["batch_uncompressed_max"] for x in cl),
        "X1 cloud cost: every batch <= 16 MiB (ledger)")
wr = [r for d in WAN for r in jl(d / "runs.jsonl") if r.get("ledger") and r["ledger"].get("batch_uncompressed_max")]
over = [r for r in wr if r["ledger"]["batches_over_max_bytes"]]
require(len(over) == 4 == BS["cloud_wan"]["runs_with_batch_over_max_bytes"]
        and all(r["condition"] == "policed" and r["ledger"]["batches_over_max_bytes"] == 1
                and r["ledger"]["batch_uncompressed_max"] == 16777265 for r in over)
        and all(r["ledger"]["batch_uncompressed_max"] <= 2**24 for r in wr if r not in over),
        "X1 cloud WAN: one batch of 16,777,265 B (49 B over 16 MiB) in each policed run (uncompressed SSH slice); "
        "every other batch <= 16 MiB")

# ============================================================================== RQ4
t4 = [r for r in jl(D["rq4"] / "trials.jsonl")]
require(all(r["system"] == "vtop" for r in t4) and len(t4) == 25, "RQ4: 25 VTOP trials on v0.11.1")
allr = (t4 + [r for r in jl(D["rq4_v070"] / "trials.jsonl") if r["system"] == "confluent"]
        + jl(D["vector"] / "trials.jsonl") + jl(D["fluentbit"] / "trials.jsonl"))
C4 = S["rq4"]["cells"]
for f in ("corrupt", "lost", "kill"):
    for sysn in ("vtop", "confluent", "vector", "fluentbit"):
        every = [r for r in allr if r["fault"] == f and r["system"] == sysn]
        rs = [r for r in every if (any("fault" in e for e in r["proxy_events"]) if f != "kill" else r["kills"] > 0)]
        c = C4[f"{f}|{sysn}"]
        ok = (c["trials"] == len(rs) and c["trials_run"] == len(every)
              and c["unsafe_trials"] == sum(r["unsafe_final"] > 0 for r in rs)
              and c["lost_committed_records_total"] == sum(r["lost_committed_records"] for r in rs)
              and c["complete"] == sum(r["complete"] for r in rs) and c["kills"] == sum(r["kills"] for r in rs)
              and c["duplicate_objects_median"] == float(np.median([r["duplicate_objects"] for r in rs])))
        require(ok, f"RQ4 {f}|{sysn}: trials, unsafe, lost records, complete, duplicates recomputed")
require(all(C4[f"{f}|vtop"]["unsafe_trials"] == 0 and C4[f"{f}|vtop"]["lost_committed_records_total"] == 0
            for f in ("corrupt", "lost", "kill")), "RQ4: VTOP 0 unsafe, 0 lost in 25 trials")
require(sum(C4[f"{f}|vtop"]["complete"] for f in ("corrupt", "lost", "kill")) == 25 and S["rq4"]["vtop_incomplete"] == 0
        and S["rq4"]["vtop_stalls_before_fault"] == 0, "RQ4: VTOP 25/25 complete, no stall (v0.7.0: 4 of 27 stalled)")
require(max(r["elapsed_s"] for r in t4) == S["rq4"]["vtop_elapsed_s_max"] and round(S["rq4"]["vtop_elapsed_s_max"]) == 27,
        "RQ4: longest VTOP trial 27 s (v0.10.4: 40 s)")
require(C4["kill|vtop"]["duplicate_objects_median"] == 0 and C4["kill|vtop"]["kills"] == 15,
        "RQ4: VTOP 0 duplicate objects (median) over 15 kills (v0.7.0: 2)")
for f in ("corrupt", "lost"):
    for sysn in ("confluent", "vector", "fluentbit"):
        require(C4[f"{f}|{sysn}"]["unsafe_trials"] == C4[f"{f}|{sysn}"]["trials"] == 10,
                f"RQ4 {sysn} {f}: committed past the damaged object in 10/10 (v0.7.0-era trials)")
require(S["rq4"]["minio_image_vtop"] != S["rq4"]["minio_image_baselines"],
        "RQ4: MinIO image digest differs between the VTOP v0.11.1 side and the baselines (same release, rebuilt)")

# ============================================================================== E-RQ5-COST
pre_cells = {}
for d in COST:
    info = json.loads((d / "run.json").read_text())
    rows = jl(d / "runs.jsonl")
    it = info["instance_type"]
    R5 = S["rq5_cost"][it]
    require(len(rows) == R5["runs"] and all(r["pass"] for r in rows) and R5["passing_runs"] == len(rows),
            f"E-RQ5-COST {it}: {len(rows)}/{len(rows)} runs pass (drained, oracle byte-exact, evidence agrees)")
    require(sum(r["oracle"]["unsafe_commits"] for r in rows) == 0 and all(r["oracle"]["complete"] for r in rows)
            and sum(r["oracle"]["multipart_objects"] or 0 for r in rows) == 0,
            f"E-RQ5-COST {it}: 0 unsafe, every archive complete, every object single-PUT")
    k = 0
    for ds in [x for x in ("ssh", "bgl", "hdfs") if x in info["matrix"]["datasets"]]:
        base = [r["mib_per_s"] for r in rows if r["dataset"] == ds and r["mode"] == "size-only"]
        for m in ("size-only", "sha256-store", "blake3-readback"):
            rs = [r for r in rows if r["dataset"] == ds and r["mode"] == m]
            thr = [r["mib_per_s"] for r in rs]
            c = R5["cells"][ds][m]
            ok = close(c["throughput_mib_s"], fci(thr, 20261121 + k), 1e-9)
            ok &= close(c["cpu_s_per_gib"], fci([r["cpu_s"] / (r["bytes"] / 2**30) for r in rs], 20261321 + k), 1e-9)
            if m != "size-only":
                ok &= close(c["diff_vs_size_only_mib_s"], fci(thr, 20261421 + k, other=base), 1e-9)
                ok &= close(c["change_vs_size_only_pct"], fpct(thr, base, 20261521 + k), 1e-9)
            ok &= close(c["allowance_exceeded_median"],
                        float(np.median([sum(v for kk, v in r["sys"].items() if kk.endswith("allowance_exceeded"))
                                         for r in rs])))
            require(ok and len(rs) == 10, f"E-RQ5-COST {it} {ds}/{m}: 10 runs; median MiB/s, change vs size-only [CI] recomputed")
            k += 1
med = S["rq5_cost"]["t4g.medium"]["cells"]
lar = S["rq5_cost"]["t4g.large"]["cells"]["hdfs"]
rb = [med[d]["blake3-readback"]["change_vs_size_only_pct"] for d in ("ssh", "bgl", "hdfs")]
require(rb[0][1] <= 0 <= rb[0][2] and rb[1][2] < 0 and rb[2][2] < 0 and [round(c[0], 1) for c in rb] == [-7.4, -6.7, -8.0],
        "E-RQ5-COST t4g.medium: BLAKE3 read-back -7.4 / -6.7 / -8.0% (SSH/BGL/HDFS), unresolved on SSH (v0.10.4: -16.3/-19.3/-17.8, all resolved)")
st = [med[d]["sha256-store"]["change_vs_size_only_pct"] for d in ("ssh", "bgl", "hdfs")]
require(all(c[1] <= 0 <= c[2] for c in st) and [round(c[0], 1) for c in st] == [-0.7, 0.5, -3.3],
        "E-RQ5-COST t4g.medium: store SHA-256 -0.7 / +0.5 / -3.3%, resolved on no dataset (v0.10.4: -3.5/-3.2/-3.3, BGL and HDFS resolved)")
require(round(lar["sha256-store"]["change_vs_size_only_pct"][0], 2) == -2.58
        and lar["sha256-store"]["change_vs_size_only_pct"][1] <= 0 <= lar["sha256-store"]["change_vs_size_only_pct"][2]
        and round(lar["blake3-readback"]["change_vs_size_only_pct"][0], 2) == -4.93 and lar["blake3-readback"]["change_vs_size_only_pct"][2] < 0,
        "E-RQ5-COST HDFS re-check (t4g.large): store SHA-256 -2.58% (unresolved), read-back -4.93% (resolved) (v0.10.4: -3.88, -18.95, both resolved)")
hm = [med["hdfs"][m]["allowance_exceeded_median"] for m in ("size-only", "sha256-store", "blake3-readback")]
hl = [lar[m]["allowance_exceeded_median"] for m in ("size-only", "sha256-store", "blake3-readback")]
require(hm == [26.0, 25.5, 1.0] and hl == [21.0, 0.0, 8.0],
        "E-RQ5-COST: ENA allowance events (median) HDFS 26/25.5/1 on t4g.medium, 21/0/8 on t4g.large (v0.10.4: 46.5/11/78, 40/28/112.5)")
require(round(med["hdfs"]["size-only"]["per_batch_total_ms_median"]) == 314
        and round(lar["size-only"]["per_batch_total_ms_median"]) == 303 and round(lar["sha256-store"]["per_batch_total_ms_median"]) == 325,
        "E-RQ5-COST: per-batch total_ms HDFS 314 (medium, size-only); 303 -> 325 ms on t4g.large (store SHA-256) (v0.10.4: 232; 239 -> 255)")

# ============================================================================== E-RQ5-WAN
W = S["rq5_wan"]
wrows, regions = [], []
for d in WAN:
    info = json.loads((d / "run.json").read_text())
    regions.append(info["region"])
    wrows += [{**r, "_region": info["region"]} for r in jl(d / "runs.jsonl")]
require(len(wrows) == 272 == W["runs"] and all(r["pass"] for r in wrows) and W["passing_runs"] == 272,
        "E-RQ5-WAN: 272/272 runs pass")
require(sum((r.get("oracle") or {}).get("unsafe_commits") or 0 for r in wrows) == 0 == W["unsafe_commits"]
        and all(r["checks"]["no_unsafe_commit"] for r in wrows), "E-RQ5-WAN: 0 unsafe commits")
require(all(sum(r["_region"] == g for r in wrows) == 68 for g in regions), "E-RQ5-WAN: 68 runs per region")
base = defaultdict(list)  # us-east-1 E-RQ5-COST SSH runs, per mode (the distance effect)
for x in jl(COST[0] / "runs.jsonl"):
    if x["dataset"] == "ssh" and x["pass"]:
        base[x["mode"]].append(x["mib_per_s_end_to_end"])
by_mode = defaultdict(list)
for r in wrows:
    by_mode[(r["_region"], r["condition"], r["mode"])].append(r)
k = 0
for g in regions:
    rg = W["regions"][g]
    per_run = [r["rtt_before"]["median_ms"] for r in wrows if r["_region"] == g]
    require(close(rg["rtt_ms_per_run_median"], round(statistics.median(per_run), 3)), f"E-RQ5-WAN {g}: per-run RTT median recomputed")
    b0 = [r["mib_per_s_end_to_end"] for r in by_mode[(g, "native", "size-only")]]
    for m in ("size-only", "sha256-store", "blake3-readback"):
        e2e = [r["mib_per_s_end_to_end"] for r in by_mode[(g, "native", m)]]
        c = rg["native"][m]
        ok = close(c["mib_s"], fci(e2e, 20261122 + k)) and close(c["vs_us_east_1_pct"], fpct(e2e, base[m], 20261322 + k))
        if m != "size-only":
            ok &= close(c["vs_size_only_pct"], fpct(e2e, b0, 20261222 + k))
        require(ok and len(e2e) == 10, f"E-RQ5-WAN {g} native {m}: median MiB/s and changes [CI] recomputed")
        k += 1
    p = [r for r in by_mode[(g, "partition", "sha256-store")]][0]
    require(p["partition"]["commits_during"] == 0 and close(rg["partition"]["first_commit_after_restore_s"],
                                                             p["partition"]["first_commit_after_restore_s"])
            and p["oracle"]["complete"] and p["oracle"]["unsafe_commits"] == 0,
            f"E-RQ5-WAN {g}: 60 s partition, 0 commits during the cut, complete, 0 unsafe")
    for m in ("sha256-store", "blake3-readback"):
        q = by_mode[(g, "sigkill", m)][0]
        require(q["oracle"]["duplicate_bytes"] == 0 and q["oracle"]["unreferenced_data_objects"] == 0
                and q["oracle"]["complete"] and close(rg["sigkill"][m]["restart_drain_s"], q["kill"]["restart_drain_s"]),
                f"E-RQ5-WAN {g} SIGKILL {m}: 0 duplicate bytes, 0 unreferenced objects, complete")
    pol = by_mode[(g, "policed", "sha256-raw-mp")][0]
    fix = by_mode[(g, "policed-fixed", "sha256-raw-mp")][0]
    require(pol["committed_bytes_final"] == pol["bytes"] and fix["committed_bytes_final"] == 0,
            f"E-RQ5-WAN {g}: policed 1 Mbit/s uplink completes with the shipped deadline; fixed 120 s commits nothing")
WC = W["claims"]
require([round(x) for x in WC["rtt_ms_range"]] == [66, 201], "E-RQ5-WAN: RTT 66-201 ms (v0.10.4: 66-196)")
require([round(x, 1) for x in WC["store_change_pct_range"]] == [-19.7, -0.1] and WC["store_resolved_regions"]
        == ["ap-northeast-1", "ap-southeast-2"],
        "E-RQ5-WAN: store SHA-256 -0.1 to -19.7%, resolved only in ap-northeast-1 and ap-southeast-2 (v0.10.4: -2.9 to -10.0%, unresolved only in eu-west-1)")
rbr = {g: W["regions"][g]["native"]["blake3-readback"]["vs_size_only_pct"][0] for g in W["regions_by_rtt"]}
require([round(x, 1) for x in WC["readback_change_pct_range"]] == [-39.5, -6.8] and WC["readback_resolved_all"]
        and WC["readback_slowdown_increases_with_rtt"] and WC["readback_slower_than_store_all"]
        and [round(rbr[g], 1) for g in W["regions_by_rtt"]] == [-6.8, -23.9, -30.7, -39.5]
        and min(rbr, key=rbr.get) == "ap-southeast-2",
        "E-RQ5-WAN: read-back -6.8 / -23.9 / -30.7 / -39.5% by RTT, resolved everywhere, growing with RTT; always above store "
        "SHA-256 (v0.10.4: -23.0 to -36.4%, not monotonic)")
xn = [statistics.median(r["drain_s"] for r in by_mode[(g, "loss5", "sha256-store")])
      / statistics.median(r["drain_s"] for r in by_mode[(g, "native", "sha256-store")]) for g in regions]
require(WC["loss_failed_batches"] == 0 and all(W["regions"][g]["loss"]["loss5"]["failed_batches"] == 0 for g in regions)
        and [round(min(xn), 1), round(max(xn), 1)] == [4.5, 8.2]
        and close(WC["loss5_x_native_range"], [round(min(xn), 2), round(max(xn), 2)], 0.006),
        "E-RQ5-WAN: 5% loss slows the drain 4.5-8.2x (drain medians); no failed batch (v0.10.4: 7.9-12.6x, one failed batch)")
pst = [W["regions"][g]["policed"]["policed"]["seal_to_commit_max_s"] for g in W["regions_by_rtt"]]
require(len(WC["policed_seal_to_commit_over_300s_regions"]) == 4 and len(WC["policed_completed_regions"]) == 4
        and WC["policed_fixed_committed_bytes"] == 0 and [round(min(pst)), round(max(pst))] == [325, 505],
        "E-RQ5-WAN: every region is a valid #663 check (> 300 s seal-to-commit, 325-505 s) (v0.10.4: Sydney only, 329 s)")
require(WC["sigkill_duplicate_bytes"] == 0 and WC["partition_commits_during_cut"] == 0, "E-RQ5-WAN: faults safe, no duplicates")

# ============================================================================== model (v010)
sw = json.loads((RES / "state-machine/results/20261120-v010-sweep.json").read_text())
prot = [r for r in sw if r["params"]["variant"] == "v010" and not r["params"].get("refusals")]
require(len(prot) == 14 and all(r["violation"] is None for r in prot) and all(r["stalled"] == 0 for r in prot)
        and all(r["damaged_commit_states"] == 0 for r in prot), "model v010: I2 holds in 14 configurations, no stall, D2 = 0")
require(max(r["states"] for r in prot) == 2356152 == S["rq1_model_claims"]["largest_safe_states"]
        and max(r["states"] for r in prot if r["params"]["per_cycle"] == 1) == 646783,
        "model v010: largest safe configuration 2,356,152 states (B = 1: 646,783)")
require(sorted({r["params"]["per_cycle"] for r in prot}) == [1, 2, 3], "model v010: safe at B = 1, 2, 3")
nh = [r for r in sw if r["params"]["variant"] == "v010-nohold"]
require(sorted(r["states"] for r in nh if r["violation"]) == [73, 393]
        and all(r["params"]["per_cycle"] == 2 for r in nh if r["violation"])
        and all(r["violation"] is None for r in nh if r["params"]["per_cycle"] == 1),
        "model ablation: no hold-back violates I2 at B = 2 (73 states), not at B = 1")
rf = sorted((r["params"]["per_cycle"], r["states"]) for r in sw if r["params"].get("refusals"))
require(rf == [(1, 53), (2, 198)] and all(r["violation"]["property"] == "I2" for r in sw if r["params"].get("refusals")),
        "model: one refused hand-back violates I2 (53 states at B = 1, 198 at B = 2)")
nm = json.loads((RES / "state-machine/results/20261120-v010-sweep-nonmonotone.json").read_text())
nmp = [r for r in nm if r["params"]["variant"] == "v010" and not r["params"].get("refusals")]
require(all(r["violation"] is None for r in nmp) and max(r["states"] for r in nmp) == 2557887
        and max(r["stalled"] for r in nmp) == 19819 and max(r["damaged_commit_states"] for r in nmp) == 2705,
        "model robustness (non-monotone point): safe to 2,557,887 states; stalls up to 19,819, D2 up to 2,705")
rn = json.loads((RES / "state-machine/results/20261120-v010-sweep-resume-newest.json").read_text())
rnp = [r for r in rn if r["params"]["variant"] == "v010" and not r["params"].get("refusals")]
require(all(r["violation"] is None and r["stalled"] == 0 and r["damaged_commit_states"] == 0 for r in rnp)
        and max(r["states"] for r in rnp) == 2263247, "model robustness (Kafka newest-row resume): safe, no stall, D2 = 0, to 2,263,247")
require(max(r["max_duplicates"] for r in prot if r["params"]["mutations"] == 0) == 0
        and max(r["max_duplicates"] for r in prot) == 4, "model: no duplicates without storage mutation; at most 4 with one")
ref = [r for r in json.loads((EXP / "rq1-source-safety/results/20261110-model-sweep/sweep.json").read_text())
       if r["params"]["variant"] == "v060"]
require(min(r["states"] for r in ref if r["violation"]) == 32, "model reference: guard-only (v0.6.0 logic) counterexample, 32 states")
MD = (RES / "state-machine/results/20261120-v010-sweep.md").read_text()
require("2,356,152 / holds" in MD and "646,783 / holds" in MD and "73 / **I2 violated**" in MD
        and "53 / **I2 violated**" in MD and "198 / **I2 violated**" in MD, "model record (20261120-v010-sweep.md) has the same counts")
require(S["rq1_model_robustness"]["nonmonotone"]["protocol_violations"] == 0
        and S["rq1_model_robustness"]["resume_newest"]["protocol_violations"] == 0
        and S["rq1_model_grouped"]["v010-nohold|B2"]["smallest_violation"] == 73, "summary model block matches the sweeps")
ab = json.loads((RES / "state-machine/results/20261121-v010-rule-ablation.json").read_text())
abh = [r for r in ab if r["params"]["variant"] == "v010-nohandback"]
abo = [r for r in ab if r["params"]["variant"] == "v010-noorder"]
require(len(abh) == 11 and sum(r["violation"] is not None for r in abh) == 7
        and min(r["states"] for r in abh if r["violation"]) == 41
        and all(r["violation"]["property"] == "I2" for r in abh if r["violation"])
        and {r["params"]["per_cycle"] for r in abh if r["violation"]} == {1, 2},
        "model rule ablation: no hand-back violates I2 in 7 of 11 configurations (B = 1 and 2), smallest 41 states")
require(len(abo) == 11 and all(r["violation"] is None for r in abo) and max(r["states"] for r in abo) == 657353,
        "model rule ablation: no read-order commit violates nothing up to 657,353 states (B = 1 and 2)")
ABL = (RES / "state-machine/results/20261121-v010-rule-ablation.md").read_text()
require("41 / **I2 violated**" in ABL and "657,353 / holds" in ABL, "model record (20261121-v010-rule-ablation.md) has the same counts")
SA = S["rq1_model_ablation"]["rows"]
require(SA["v010-nohandback"]["smallest_violation"] == 41 and SA["v010-nohandback"]["violated"] == 7
        and SA["v010-noorder"]["violated"] == 0 and SA["v010-noorder"]["states_max"] == 657353,
        "summary rq1_model_ablation matches the rule-ablation run")


# ============================================================================== model (v011, pipelined path; C50)
# Recomputed from the C45 result files without analyze.py: the protocol grid (rows in seal order, N >= 3, no extra
# fault), the configuration without #924 (rows written by the upload tasks), the refused hand-back, and the rule ablation.
m11 = json.loads((RES / "state-machine/results/20261122-v011-pipelined.json").read_text())
a11 = json.loads((RES / "state-machine/results/20261122-v011-rule-ablation.json").read_text())
_extra = lambda p: p["refusals"] or p["insert_fails"] or p["loss_any"]  # noqa: E731
p11 = [r for r in m11 if r["params"]["rows"] == "seal" and r["params"]["ranges"] >= 3 and not _extra(r["params"])]
require(len(p11) == 20 and all(r["violation"] is None for r in p11)
        and max(r["states"] for r in p11) == 10302437 == S["rq1_model_v011"]["claims"]["largest_safe_states"]
        and sorted({r["params"]["width"] for r in p11}) == [1, 2, 3] and max(r["params"]["ranges"] for r in p11) == 4,
        "model v011: rows in read order (#924): 0 violations in 20 configurations, N <= 4, W <= 3, up to 10,302,437 states")
require(all(r["hole_states"] == 0 and r["stalled"] == 0 and r["deadlocks"] == 0 and r["damaged_commit_states"] == 0
            for r in p11), "model v011: no row hole above C in any down state, no stall, no deadlock, D2 = 0")
t11 = [r for r in m11 if r["params"]["rows"] == "task" and not _extra(r["params"])]
tv = [r for r in t11 if r["violation"]]
tmin = min(tv, key=lambda r: r["states"])
require(len(t11) == 16 and len(tv) == 6 and all(r["violation"]["property"] == "I2" for r in tv)
        and all(r["params"]["width"] == 2 for r in tv) and tmin["states"] == 121
        and (tmin["params"]["ranges"], tmin["params"]["width"], tmin["params"]["fails"], tmin["params"]["crashes"]) == (2, 2, 0, 1)
        and len(tmin["violation"]["trace"]) - 1 == 9 and any("crash(kill)" in x for x in tmin["violation"]["trace"]),
        "model v011: rows written by the upload tasks violate I2 with one kill at W = 2 (121 states, 9 steps), never at W = 1")
rf11 = [r for r in m11 if r["params"]["refusals"]]
require(len(rf11) == 1 and rf11[0]["states"] == 278 and rf11[0]["violation"]["property"] == "I2",
        "model v011: one refused hand-back violates I2 (278 states, W = 2)")
def _abl(v):
    g = [r for r in a11 if r["params"]["variant"] == v]
    vv = [r for r in g if r["violation"]]
    m = min(vv, key=lambda r: r["states"])
    return len(g), len(vv), m["states"], m["params"]["width"], sorted({r["params"]["width"] for r in vv})
require(_abl("v011-noorder") == (15, 8, 28, 2, [2]),
        "model v011 ablation: front-only commit necessary at W = 2 (28 states, no fault), not at W = 1")
require(_abl("v011-nohandback") == (15, 9, 46, 1, [1, 2]), "model v011 ablation: hand-back necessary (46 states, W = 1 and 2)")
require(_abl("v011-nosupersede") == (15, 5, 131, 2, [2]),
        "model v011 ablation: superseding (the hold) necessary at W = 2 (131 states), not at W = 1")
require(all(r["violation"]["property"] == "I2" for r in a11 if r["violation"]), "model v011 ablation: every violation is I2")
MD11 = (RES / "state-machine/results/20261122-v011-pipelined.md").read_text()
require("**10,302,437**" in MD11 and "| **2,2,0,1,0,0** | **I2 violated** | **121** | **9** |" in MD11
        and "28 / **I2**" in MD11 and "131 / **I2**" in MD11 and "46 / **I2**" in MD11,
        "model record (20261122-v011-pipelined.md) has the same counts")
C11 = S["rq1_model_v011"]["claims"]
require((C11["protocol_configs"], C11["protocol_violations"], C11["task_smallest_violation"], C11["task_smallest_violation_steps"],
         C11["noorder_smallest_violation"], C11["nohandback_smallest_violation"], C11["nosupersede_smallest_violation"],
         C11["refusal_smallest_violation"], C11["protocol_hole_states"]) == (20, 0, 121, 9, 28, 46, 131, 278, 0),
        "summary rq1_model_v011 matches the v011 result files")

# ============================================================================== E-RQ5-TAMPER (H2.5-H2.7)
TD = EXP / "rq5-cloud/tamper/results/20261123T075008Z-i-0984271bb850a5b29"
TL = [EXP / "rq5-cloud/tamper/results" / n for n in
      (f"{V0111_DATE}-local-minio-v0111", f"{V0111_DATE}-local-minio-v0111-rep2", f"{V0111_DATE}-local-al2023-linux-v0111")]
TS = S["rq5_tamper"]


def cases_of(d: Path) -> dict:
    out = {}
    for x in jl(d / "cases.jsonl"):
        out[x["id"]] = x  # the campaign's rule: a re-run of a case id replaces the earlier line
    return out


tm = json.loads((TD / "run.json").read_text())
require(tm["vtop_commit"].startswith(BUILD) and tm["vtopctl_version"] == f"vtopctl {VERSION}" and tm["endpoint"] == "aws"
        and tm["instance_type"] == "t4g.small" and tm["az"] == "us-east-1a",
        f"E-RQ5-TAMPER: Amazon S3 (us-east-1a), t4g.small, vtop-engine {VERSION} at {BUILD}")
require(tm["reimpl_check"]["ok"] and all(tm["reimpl_check"]["manifests"]) and all(tm["reimpl_check"]["receipts"])
        and all(tm["reimpl_check"]["audit_links"]) and TS["reimpl_check_ok"],
        "E-RQ5-TAMPER: tamper tool's manifest/receipt hash+MAC and audit links match the engine's own")
pf = tm["preflight"]
require(pf["plain"]["versioning"] is None and "ObjectLockConfigurationNotFound" in str(pf["plain"]["object_lock"])
        and pf["lock"]["versioning"] == "Enabled" and pf["lock"]["object_lock"]["ObjectLockEnabled"] == "Enabled"
        and tm["object_lock"].startswith("governance"),
        "E-RQ5-TAMPER: plain bucket unversioned without Object Lock; lock bucket versioned with Object Lock (governance)")
tc = cases_of(TD)
V = lambda c, k: tc[c]["verdicts"][k]["verdict"]  # noqa: E731
require(len(tc) == 55 == TS["cases"], "E-RQ5-TAMPER: 55 cases")
hyp = defaultdict(int)
for x in tc.values():
    hyp[x["hypothesis"]] += 1
require(dict(hyp) == {"H2.5": 21, "H2.6": 21, "H2.7": 13}
        and {h: sum(v.values()) for h, v in TS["cases_by_hypothesis"].items()} == dict(hyp),
        "E-RQ5-TAMPER: 21 / 21 / 13 cases for H2.5 / H2.6 / H2.7")
skipped = sorted(c for c, x in tc.items() if x.get("skipped"))
require(skipped == ["VER-SUSPEND-NEW", "VER-SUSPEND-RUNNING"] == TS["skipped_local_only"],
        "E-RQ5-TAMPER: only the two suspended-versioning cases are local only")
# v0.10.3+ #882: the recorded expectation (v0.10.2: verify-manifest passes a swapped manifest, a stated limit) no longer
# holds; analyze.py --set v0104/v0110 counts these four checks as caught (summary rq5_tamper.engine_changes).
# v0.11.1 (C48): the v0.11.1 runs used the current tamper.py, whose expectations already include #882, so no check
# differs and summary rq5_tamper has no engine_changes (SETS["v0111"]["tamper_engine_changes"] is empty).
CHG = {("MAC-SWAP-OFF", "vm_noledger"), ("MAC-SWAP-OFF", "vm_ledger"), ("MAC-SWAP-ON", "vm_noledger"), ("MAC-SWAP-ON", "vm_ledger")}
miss = {(c, k["verifier"]) for c, x in tc.items() for k in x["checks"] if not k["match"]}
require(miss == set() and all(k["observed"] == "failed" for c, x in tc.items() for k in x["checks"] if (c, k["verifier"]) in CHG)
        and not TS.get("engine_changes")
        and not any(x.get("error") for x in tc.values()) and TS["differs_on_aws"] == [],
        "E-RQ5-TAMPER: every observed verdict equals its expected one, the four #882 swap checks observed failed (caught); "
        "no case error (v0.10.4: those four differed from the v0.10.2 expectations)")
lim = sorted(c for c, x in tc.items() if any(k["limit"] and k["match"] for k in x["checks"]))
require(lim == TS["limit_cases"] and len(lim) == 15
        and sum(n for o, n in TS["outcomes"].items() if "NOT CAUGHT" in o) == 15,
        "E-RQ5-TAMPER: 15 cases measure a stated limit (NOT CAUGHT by design; v0.10.2: 17, the two swaps are now caught)")
prev = sorted(c for c, x in tc.items() if x["checks"] and all(k["verifier"] in ("store", "sql", "scrub", "audit_verify",
              "scrub.retention") for k in x["checks"]) and any(k["verifier"] in ("store", "sql") and k["observed"] == "refused"
              for k in x["checks"]) and not any(k["verifier"] == "scrub" and k["observed"] != "ok" for k in x["checks"]))
require(prev == TS["prevented_cases"] and len(prev) == 6, "E-RQ5-TAMPER: 6 tampers refused by S3 or the ledger database")
# H2.5 signed manifests
for c in ("MAC-FORGE-ON-B", "MAC-FORGE-ON-BL", "MAC-STRIP-ON-BL", "MAC-FOREIGN-BL"):
    require(V(c, "scrub") == "unauthenticated" and V(c, "vm_noledger") == "failed" and V(c, "recovery") == "replayed",
            f"E-RQ5-TAMPER {c}: MAC on -> scrub unauthenticated, stand-alone verify-manifest failed, recovery replayed")
require(V("MAC-FORGE-OFF-B", "scrub") == "unauthenticated" and V("MAC-FORGE-OFF-B", "vm_ledger") == "failed"
        and V("MAC-FORGE-OFF-B", "recovery") == "replayed" and V("MAC-FORGE-OFF-B", "vm_noledger") == "passed",
        "E-RQ5-TAMPER: MAC off, bucket only -> caught via the ledger digest; stand-alone verify-manifest passes (limit)")
for c in ("MAC-FORGE-OFF-BL", "MAC-FORGE-OFF-BL-RCPT", "MAC-LEAKED-BL"):
    require(V(c, "scrub") == "ok" and V(c, "recovery") == "committed" and V(c, "vm_noledger") == "passed"
            and tc[c]["verdicts"]["recovery"]["forged_content_committed"] is True,
            f"E-RQ5-TAMPER {c}: NOT CAUGHT, recovery committed the forged content (limit)")
require(sorted(TS["forged_content_committed"]) == ["MAC-FORGE-OFF-BL", "MAC-FORGE-OFF-BL-RCPT", "MAC-LEAKED-BL"],
        "E-RQ5-TAMPER: forged content committed only with MAC off + rewritten ledger, or with the leaked key")
require(tc["MAC-FORGE-OFF-BL-RCPT"]["verdicts"]["scrub"]["receipt"] == "mismatched"
        and tc["MAC-FORGE-OFF-BL"]["verdicts"]["scrub"]["receipt"] == "ok",
        "E-RQ5-TAMPER: MAC off + ledger: only an untouched receipt reveals the forgery")
mr = tc["MAC-RETIRED-BL"]["verdicts"]
require(mr["scrub_rotated"]["verdict"] == "ok" and mr["scrub_retired"]["verdict"] == "unauthenticated"
        and mr["vm_noledger_retired"]["verdict"] == "failed" and mr["recovery_retired"]["verdict"] == "replayed",
        "E-RQ5-TAMPER: leaked key -> not caught after rotation, caught once the key is retired")
for c in ("MAC-SWAP-OFF", "MAC-SWAP-ON"):
    require(V(c, "scrub") == "unauthenticated" and V(c, "recovery") == "replayed" and V(c, "vm_noledger") == "failed"
            and V(c, "vm_ledger") == "failed",
            f"E-RQ5-TAMPER {c}: swap caught by scrub, recovery and verify-manifest (#882; v0.10.2 passed verify-manifest)")
require(tc["RCPT-BY-OFF"]["verdicts"]["scrub"]["receipt"] == "ok" and tc["RCPT-METHOD-OFF"]["verdicts"]["scrub"]["receipt"] == "ok"
        and tc["RCPT-CLASS-OFF"]["verdicts"]["scrub"]["receipt"] == "mismatched"
        and all(tc[c]["verdicts"]["scrub"]["receipt"] in ("invalid", "mismatched") for c in ("RCPT-EDIT-ON", "RCPT-EDIT-NOHASH-ON", "RCPT-SWAP-ON")),
        "E-RQ5-TAMPER: receipts: MAC on edits/swap caught; MAC off verified_by/method edits not caught, class edit caught")
require(V("OBJ-FLIP-ON", "check_storage") == "passed" and V("OBJ-FLIP-ON", "scrub") == "mismatched"
        and V("OBJ-TRUNC-ON", "check_storage") == "failed" and V("OBJ-DEL-ON", "check_storage") == "failed"
        and all(V(c, "recovery") == "replayed" for c in ("OBJ-FLIP-ON", "OBJ-TRUNC-ON", "OBJ-DEL-ON")),
        "E-RQ5-TAMPER: object damage replayed; HEAD-only storage audit misses the same-size flip (limit)")
# H2.6 versioning and Object Lock
require(all(V(c, "scrub") == "mismatched" for c in ("VER-OVR-MAN", "VER-OVR-OBJ", "VER-OVR-BOTH-OFF", "VER-ROLLBACK"))
        and V("VER-DELMARK", "scrub") == "missing" and V("VER-DELPIN", "scrub") == "missing"
        and all(TS["versioned_original_still_stored"].values()) and len(TS["versioned_original_still_stored"]) == 3,
        "E-RQ5-TAMPER: versioned bucket -> scrub reports overwrite, rollback, delete marker; originals kept")
require(V("VER-OVR-MAN", "recovery") == "committed" and V("VER-ROLLBACK", "recovery") == "committed"
        and V("VER-DELMARK", "recovery") == "committed" and V("VER-OVR-OBJ", "recovery") == "replayed"
        and V("VER-DELPIN", "recovery") == "replayed" and V("NOVER-ROLLBACK", "recovery") == "replayed"
        and V("NOVER-ROLLBACK", "scrub") == "unauthenticated",
        "E-RQ5-TAMPER: recovery reads the pinned manifest version (not the rollback); pinned version deleted -> replayed")
require(V("VER-ROLLBACK", "vm_noledger") == "passed" and V("VER-ROLLBACK", "vm_ledger") == "passed",
        "E-RQ5-TAMPER: a rollback manifest passes stand-alone verify-manifest (limit)")
for c in ("LOCK-DELVER-OBJ", "LOCK-DELVER-MAN", "LOCK-SHORTEN"):
    require(V(c, "store") == "refused" and "AccessDenied" in tc[c]["verdicts"]["store"]["calls"][0]["error"]
            and tc[c]["facts"]["locked_version_intact"], f"E-RQ5-TAMPER {c}: S3 refused (AccessDenied); locked version intact")
require(V("VER-SUSPEND-LOCKED", "store") == "refused" and tc["VER-SUSPEND-LOCKED"]["facts"]["versioning_after"] == "Enabled",
        "E-RQ5-TAMPER: S3 refused to suspend versioning on the Object Lock bucket")
require(all(V(c, "store") == "accepted" and tc[c]["facts"]["locked_version_intact"] for c in ("LOCK-OVR-OBJ", "LOCK-OVR-MAN", "LOCK-DELMARK-OBJ"))
        and V("LOCK-OVR-OBJ", "scrub") == "mismatched" and V("LOCK-OVR-MAN", "scrub") == "mismatched"
        and V("LOCK-DELMARK-OBJ", "scrub") == "missing",
        "E-RQ5-TAMPER: Object Lock accepts an overwrite or plain delete (new version / marker); scrub reports it; locked bytes kept")
require(V("LOCK-BYPASS-CLEAR", "store") == "accepted" and tc["LOCK-BYPASS-CLEAR"]["verdicts"]["scrub"]["retention"] == "missing",
        "E-RQ5-TAMPER: a governance-bypass retention clear is accepted by S3 and reported by the retention check")
require(V("VER-REFUSE-UNVERSIONED", "engine_start") == "refused" and V("LOCK-REFUSE-PLAIN", "engine_start") == "refused",
        "E-RQ5-TAMPER: the engine refuses to start on a bucket without the versioning or Object Lock it is configured to need")
# H2.7 audit trail and coverage
require(all(V(c, "sql") == "refused" for c in ("AUD-UPDATE-TRIGGER", "AUD-DELETE-TRIGGER"))
        and all(V(c, "audit_verify") == "failed" for c in ("AUD-EDIT", "AUD-DELETE-MID", "AUD-SWAP", "AUD-RECOMPUTE-NOKEY",
                                                            "AUD-REWRITE-ALL-NOKEY")),
        "E-RQ5-TAMPER: audit UPDATE/DELETE refused; edit, mid delete, swap, keyless rewrite break the chain")
require(V("AUD-TRUNCATE", "audit_verify") == "passed" and V("AUD-TRUNCATE", "anchor") == "differs"
        and V("AUD-RECOMPUTE-UNKEYED", "audit_verify") == "passed" and V("AUD-RECOMPUTE-LEAKED", "audit_verify") == "passed"
        and V("COV-DELETE-MID", "coverage") == "hole" and V("COV-DELETE-END", "coverage") == "no_hole",
        "E-RQ5-TAMPER: not caught: truncated tail (only a kept anchor), unkeyed or leaked-key recompute, last ledger row")
# Agreement with the three local runs (lab runs on MinIO)
for d in TL:
    lc = cases_of(d)
    require(json.loads((d / "run.json").read_text())["vtop_commit"].startswith(BUILD), f"E-RQ5-TAMPER local {d.name}: same build")
    comp = [c for c in tc if not tc[c].get("skipped") and not lc[c].get("skipped")]
    same = [c for c in comp if [k["observed"] for k in tc[c]["checks"]] == [k["observed"] for k in lc[c]["checks"]]]
    require(len(comp) == len(same) == 53 and TS["agreement_with_local"][d.name] == {"comparable": 53, "agree": 53, "differ": []},
            f"E-RQ5-TAMPER: AWS agrees with local {d.name} in 53/53 comparable cases")
    require([k["observed"] for k in lc["VER-SUSPEND-NEW"]["checks"]] == ["refused"],
            f"E-RQ5-TAMPER local {d.name}: a new engine refuses a bucket whose versioning was suspended")
    w = [k for k in lc["VER-SUSPEND-RUNNING"]["checks"] if k["verifier"] == "writes_after_suspension"][0]
    r_ = [k for k in lc["VER-SUSPEND-RUNNING"]["checks"] if k["verifier"] == "running_engine"][0]
    require(w["observed"] == 1 and w["expected"] == 0 and r_["observed"] == "committed_nothing",
            f"E-RQ5-TAMPER local {d.name}: suspended versioning under a running engine -> nothing committed, 1 write "
            "(the batch in flight; #883; v0.10.2: 10)")
# Paper table rows, recomputed from the cases with this script's own verifier codes
CODE = {"engine_start": "E", "store": "S3", "sql": "D", "scrub": "S", "scrub.receipt": "C", "scrub_require.receipt": "C",
        "scrub.retention": "T", "scrub_rotated": "S", "scrub_retired": "S$^r$", "vm_noledger": "V",
        "vm_noledger_retired": "V$^r$", "vm_ledger": "V$_\\ell$", "recovery": "R", "recovery_retired": "R$^r$",
        "check_storage": "Z", "audit_verify": "A", "anchor": "H", "coverage": "K"}
CAUGHT_V = {"scrub": lambda v: v not in ("ok", "limited", "locked", None, True), "vm": lambda v: v == "failed",
            "recovery": lambda v: v == "replayed", "check_storage": lambda v: v == "failed",
            "engine_start": lambda v: v == "refused", "audit_verify": lambda v: v == "failed",
            "anchor": lambda v: v == "differs", "coverage": lambda v: v == "hole", "store": lambda v: v == "refused",
            "sql": lambda v: v == "refused"}
ok_rows = True
covered = []
for row in TS["rows"]:
    got_c, got_n = set(), set()
    for c in row["cases"]:
        covered.append(c)
        for k in tc[c]["checks"]:
            code = CODE.get(k["verifier"])
            if code is None:
                continue
            base = k["verifier"].split(".")[0]
            fn = next(f for p, f in CAUGHT_V.items() if base.startswith(p))
            if k["limit"] and k["match"]:
                got_n.add(code)
            elif fn(k["observed"]):
                got_c.add(code)
    ok_rows &= got_c == set(row["caught_by"]) and got_n == set(row["not_caught_by"])
require(ok_rows and len(TS["rows"]) == 19, "E-RQ5-TAMPER: every paper-table row's caught / not-caught verifiers recomputed")
require(len(covered) == len(set(covered)) == 48 and not set(covered) & set(skipped),
        "E-RQ5-TAMPER: paper table covers 48 cases once (55 minus 2 start-up refusals, 3 controls, 2 local-only)")

# ============================================================================== E-RQ5-SCALE (H3.7)
SD = EXP / "rq5-cloud/scale/results/20261123T074858Z-scale"
SS = S["rq5_scale"]
sched = json.loads((SD / "schedule.json").read_text())
hosts = sorted(p for p in SD.iterdir() if p.is_dir() and p.name.startswith("h"))
hj = [json.loads((h / "host.json").read_text()) for h in hosts]
require(len(hj) == 8 and all(h["vtop"]["commit"].startswith(BUILD) and h["vtop"]["version"] == VERSION for h in hj)
        and {h["instance_type"] for h in hj} == {"t4g.large"} and {h["availability_zone"] for h in hj} == {"us-east-1a"}
        and len({h["instance_id"] for h in hj}) == 8, f"E-RQ5-SCALE: 8 separate t4g.large hosts in us-east-1a, vtop-engine {VERSION}")
erecs = [json.loads(x) for h in hosts for x in (h / "engines.jsonl").read_text().splitlines() if x.strip()]
require(len(erecs) == 198 == SS["engine_runs"] == SS["engine_runs_passing"] and all(r["pass"] for r in erecs),
        "E-RQ5-SCALE: 198/198 engine-runs pass the oracle and evidence checks")
require(sum(r["oracle"]["unsafe_commits"] for r in erecs) == 0 == SS["unsafe"] and all(r["oracle"]["complete"] for r in erecs)
        and sum(r["oracle"]["bad_objects"] for r in erecs) == 0, "E-RQ5-SCALE: 0 unsafe commits, every archive complete")
require(len({r["prefix"] for r in erecs}) == 198 and all(r["oracle"]["multipart_objects"] == 0 for r in erecs),
        "E-RQ5-SCALE: each engine-run wrote its own prefix, single-PUT objects")
done = {r["step"] for r in erecs}
require(len(sched["steps"]) == 46 and all(s["id"] in done for s in sched["steps"]) and SS["steps_executed"] == 46,
        "E-RQ5-SCALE: 46/46 scheduled steps executed")
by_step = defaultdict(list)
for r in erecs:
    by_step[r["step"]].append(r)
with open(SD / "steps.csv") as fh:
    scsv = {r["step"]: r for r in csv.DictReader(fh)}
require(all(close(float(scsv[s]["agg_mib_s"]), round(sum(r["mib_per_s"] for r in by_step[s]), 3), 1e-6) for s in scsv),
        "E-RQ5-SCALE: every step's aggregate = sum of its engines' steady MiB/s")
scale_ids = defaultdict(list)
for s in sched["steps"]:
    if s["kind"] == "scale":
        scale_ids[s["n"]].append(s["id"])
agg = {n: [sum(r["mib_per_s"] for r in by_step[i]) for i in ids] for n, ids in scale_ids.items()}
agg = {n: [round(x, 3) for x in v] for n, v in agg.items()}
eng = {n: [r["mib_per_s"] for i in ids for r in by_step[i]] for n, ids in scale_ids.items()}
require(sorted(scale_ids) == [1, 2, 4, 8] and all(len(v) == 10 for v in scale_ids.values()), "E-RQ5-SCALE: 10 steps per N = 1, 2, 4, 8")


def ratio(num, den, sc, seed, B=10_000):
    x, y = np.asarray(num, float), np.asarray(den, float)
    rng = np.random.default_rng(seed)
    xs = np.median(x[rng.integers(0, len(x), (B, len(x)))], axis=1)
    ys = np.median(y[rng.integers(0, len(y), (B, len(y)))], axis=1)
    s = xs / (sc * ys)
    return [round(float(np.median(x)) / (sc * float(np.median(y))), 4), round(float(np.quantile(s, 0.025)), 4),
            round(float(np.quantile(s, 0.975)), 4)]


for k, n in enumerate([1, 2, 4, 8]):
    e = SS["per_n"][str(n)]
    require(close(e["aggregate_mib_s"], fci(agg[n], 20261124 + k)) and close(e["per_engine_mib_s"], fci(eng[n], 20261224 + k)),
            f"E-RQ5-SCALE N = {n}: aggregate and per-engine median MiB/s [CI] recomputed")
    if n != 1:
        require(close(e["efficiency"], ratio(agg[n], agg[1], n, 20261324 + k))
                and close(e["per_engine_change_vs_n1_pct"], fpct(eng[n], eng[1], 20261424 + k)),
                f"E-RQ5-SCALE N = {n}: efficiency and per-engine change vs N = 1 [CI] recomputed")
    recs = [r for i in scale_ids[n] for r in by_step[i]]
    peak = max(sum(v for r in by_step[i] for t, v in r["requests"]["attempts_per_s"].items() if int(t) == sec)
               for i in scale_ids[n] for sec in {int(t) for r in by_step[i] for t in r["requests"]["attempts_per_s"]})
    require(sum(r["requests"]["retries_total"] for r in recs) == 0 == e["s3_retries"]
            and sum(r["requests"]["throttle_verdicts_total"] for r in recs) == 0 == e["s3_throttle_verdicts"]
            and sum(r["engine_log"]["events"].get("upload_throttled", 0) for r in recs) == 0 == e["engine_throttle_events"]
            and peak == e["s3_peak_attempts_per_s_max"] and e["unsafe"] == 0 and e["engine_runs"] == len(recs) == 10 * n,
            f"E-RQ5-SCALE N = {n}: 0 S3 retries, 0 throttling, peak {peak} attempts/s, 0 unsafe in {len(recs)} engine-runs")
require([round(SS["per_n"][n]["aggregate_mib_s"][0], 2) for n in ("1", "2", "4", "8")] == [171.65, 356.4, 701.67, 1372.15]
        and round(SS["claims"]["efficiency_ci_low_min"], 2) == 0.94 and SS["claims"]["efficiency_point_range"][0] >= 0.99
        and [round(x, 3) for x in SS["claims"]["efficiency_point_range"]] == [0.999, 1.038]
        and [round(x, 2) for x in SS["claims"]["efficiency_n8"]] == [1.0, 0.94, 1.05]
        and all(abs(x) <= 3.2 for x in SS["claims"]["per_engine_change_point_range"])
        and SS["claims"]["peak_s3_attempts_per_s_n8"] == 593,
        "E-RQ5-SCALE: 171.7 / 356.4 / 701.7 / 1,372.1 MiB/s; efficiency 0.999-1.038 (N = 8: 1.00 [0.94, 1.05]); per engine within 3.1%; "
        "peak 593 attempts/s (v0.10.4: 45.3-369.3, 1.015-1.024, 2.4%, 154)")
# Supplement facts: concurrency of the engines, host load and network shaping per N (host steps.jsonl)
hsteps = defaultdict(list)
for h in hosts:
    for x in (h / "steps.jsonl").read_text().splitlines():
        if x.strip():
            y = json.loads(x)
            if not y.get("idle"):
                hsteps[y["step"]].append(y)
ENA_K = ("bw_in_allowance_exceeded", "bw_out_allowance_exceeded", "pps_allowance_exceeded",
         "conntrack_allowance_exceeded", "linklocal_allowance_exceeded")
for n in (1, 2, 4, 8):
    e = SS["per_n"][str(n)]
    ena = sum((y.get("sys") or {}).get(k, 0) for i in scale_ids[n] for y in hsteps[i] for k in ENA_K)
    ov = min(float(scsv[i]["window_overlap_fraction"]) for i in scale_ids[n])
    sk = max(float(scsv[i]["start_skew_s"]) for i in scale_ids[n])
    require(ena == e["ena_allowance_exceeded_sum"] and close(ov, e["window_overlap_fraction_min"], 1e-6)
            and close(sk, e["start_skew_s_max"], 1e-6) and ov >= 0.898 and sk <= 0.028
            and 70 <= e["host_cpu_busy_pct_median"] <= 71 and 1.35 <= e["per_engine_cores_median"] <= 1.37
            and ena == {1: 183, 2: 670, 4: 1282, 8: 3200}[n],
            f"E-RQ5-SCALE N = {n}: {ena} network-allowance events, overlap >= {ov}, start skew <= {sk} s, host CPU ~71%, "
            "~1.36 cores per engine (v0.10.4: overlap >= 0.95, ~25%, ~0.45 cores)")
ctl_ids = [s["id"] for s in sched["steps"] if s["kind"] == "control"]
ctl_e = [r["mib_per_s"] for i in ctl_ids for r in by_step[i]]
ctl_a = [round(sum(r["mib_per_s"] for r in by_step[i]), 3) for i in ctl_ids]
CS = SS["control_size_only"]
require(len(ctl_ids) == 5 and all(r["mode"] == "size-only" for i in ctl_ids for r in by_step[i])
        and close(CS["per_engine_mib_s"], fci(ctl_e, 20261524))
        and close(CS["sha256_vs_size_only_per_engine_pct"], fpct(eng[8], ctl_e, 20261624))
        and close(CS["sha256_vs_size_only_aggregate_pct"], fpct(agg[8], ctl_a, 20261724))
        and round(CS["sha256_vs_size_only_aggregate_pct"][0], 2) == -2.43
        and CS["sha256_vs_size_only_aggregate_pct"][1] <= 0 <= CS["sha256_vs_size_only_aggregate_pct"][2]
        and round(CS["sha256_vs_size_only_per_engine_pct"][0], 2) == -0.61
        and CS["sha256_vs_size_only_per_engine_pct"][1] <= 0 <= CS["sha256_vs_size_only_per_engine_pct"][2]
        and round(CS["per_engine_mib_s"][0], 1) == 173.9,
        "E-RQ5-SCALE: store SHA-256 vs size-only at N = 8: -2.43% aggregate, -0.61% per engine, both unresolved; size-only "
        "173.9 MiB/s per engine [CI] recomputed (v0.10.4: -4.71% / -4.53% resolved, 48.5 MiB/s)")

# ============================================================================== E-RQ5-PERF (H4.2)
# Every per-run rate and CPU figure is recomputed from the observer's series (series/<run>.json.gz: committed and
# archived byte curves on the broker clock, the sink's CPU samples, the kill event), not read from runs.jsonl; the
# bootstraps then use the campaign analyzer's seed sequence (perf/analyze.py leg_summary: k0 = 100000 x leg index).
import gzip  # noqa: E402

PD = [EXP / "rq5-cloud/perf/results/20261123T075048Z-use1-broker-i-00532983fc83689ec/results",
      EXP / "rq5-cloud/perf/results/20261123T074943Z-apse2-broker-i-0e4683214148dd05c/results"]
PF = S["rq5_perf"]
PORDER = ["vtop-size-only", "vtop-sha256-store", "vtop-blake3-readback", "vtop-sha256-gzip6", "confluent", "vector",
          "fluentbit"]
PREF, PSINKS = "vtop-sha256-store", ["confluent", "vector", "fluentbit"]


def p_cross(ser, total, frac):
    return next(((t, v) for t, v in ser if v >= frac * total), None)


def p_rate(ser, total):
    a, b = p_cross(ser, total, 0.1), p_cross(ser, total, 0.9)
    return None if not a or not b or b[0] <= a[0] else (a[0], b[0], (b[1] - a[1]) / (b[0] - a[0]))


def p_cpu_at(samples, t):
    prev = None
    for s_ in samples:
        if s_["t"] >= t:
            return s_["cpu_s"] if prev is None else prev["cpu_s"] + (t - prev["t"]) / max(1e-9, s_["t"] - prev["t"]) * (s_["cpu_s"] - prev["cpu_s"])
        prev = s_
    return prev["cpu_s"] if prev else None


def p_series(d, r, poll):
    """Recompute committed/archived/done MiB/s, CPU s/GiB and, for a kill run, the recovery times of one run."""
    ser = json.load(gzip.open(d / "series" / f"{r['run']}.json.gz"))
    total = r["throughput"]["total_payload_bytes"]
    cs = [(t, v) for t, v in ser["committed_bytes"]]
    cs = [(t, v) for (t, _), v in zip(cs, np.maximum.accumulate([v for _, v in cs]).tolist())] if cs else []
    as_ = [(t, v) for t, v in ser["archived_bytes"]]
    ds, ci_, ai_, cv, av = [], 0, 0, 0, 0
    for t in sorted({t for t, _ in cs} | {t for t, _ in as_}):  # done = min(committed, archived) as a step series
        while ci_ < len(cs) and cs[ci_][0] <= t:
            cv = cs[ci_][1]
            ci_ += 1
        while ai_ < len(as_) and as_[ai_][0] <= t:
            av = as_[ai_][1]
            ai_ += 1
        ds.append((t, min(cv, av)))
    out = {}
    for nm, s_ in (("committed", cs), ("archived", as_), ("done", ds)):
        x = p_rate(s_, total)
        if x:
            out[nm] = (round(x[2] / 2**20, 3), round(x[0], 3), round(x[1], 3))  # window as stored (ms resolution)
    if r["type"] == "tput" and "done" in out:
        mib, lo, hi = out["done"]
        c_lo, c_hi = p_cpu_at(ser["sink_samples"], lo), p_cpu_at(ser["sink_samples"], hi)
        out["cpu_s_per_gib"] = round((c_hi - c_lo) / (mib * (hi - lo) / 1024), 3)
        out["cores"] = round((c_hi - c_lo) / (hi - lo), 3)
    k_ = ser.get("kill")
    if k_:
        tk, tr = k_["t_kill"], k_["t_restart"]
        pre = [(t, v) for t, v in cs if t <= tk]
        t_base = tr + 3 * poll
        base_v = max([v for t, v in cs if t <= t_base] or [pre[-1][1] if pre else 0])
        fc = next((t for t, v in cs if t > t_base and v > base_v), None)
        out["ready_s"] = round(k_["t_ready"] - tk, 3)
        out["first_commit_after_s"] = None if fc is None else round(fc - tk, 3)
    return out


def p_rejudged(d, rows):
    """Apply offline re-judgements (rejudge-*.json beside the leg's results) and check them: the file's on-VM oracle
    must equal runs.jsonl's, and, when the run's kept S3 objects are present locally (.tmp/perf-diag-<n>/, not in
    git), rejudge.py is run again from them and must give the same re-judged oracle."""
    out = []
    for f in sorted(d.parent.glob("rejudge-*.json")):
        rj = json.loads(f.read_text())
        r = next(x for x in rows if x["run"] == rj["run"])
        require({k: v for k, v in r["oracle"].items() if k != "partitions"} == rj["on_vm_oracle"],
                f"E-RQ5-PERF {rj['run']}: rejudge file's on-VM oracle equals runs.jsonl")
        o = rj["rejudged_oracle"]
        objs = ROOT / ".tmp" / f"perf-diag-{rj['run'].split('-')[0]}" / rj["run"]
        lines = objs.parent / "hdfs.log"
        if objs.is_dir() and lines.exists():
            with tempfile.TemporaryDirectory() as tmp:
                subprocess.run([sys.executable, str(EXP / "rq5-cloud/perf/rejudge.py"), "--run-dir", str(d.parent),
                                "--run", rj["run"], "--objects", str(objs), "--lines-file", str(lines),
                                "--out", f"{tmp}/r.json"], check=True, capture_output=True)
                again = json.loads(Path(f"{tmp}/r.json").read_text())["rejudged_oracle"]
            require(again == o, f"E-RQ5-PERF {rj['run']}: re-judgement reproduced from the {len(list(objs.iterdir()))} kept objects")
        require(o["complete"] and not o["unsafe_final"] and not o["lost_committed_records"] and not o["missing_records"],
                f"E-RQ5-PERF {rj['run']}: re-judged complete, 0 unsafe, 0 lost, 0 missing "
                f"(on the VM: {rj['on_vm_oracle']['missing_records']} missing, a locate() tie-break)")
        r["oracle"] = {k: v for k, v in o.items() if k != "ambiguous_placements"}
        r["pass"] = True
        out.append(r["run"])
    return out


pruns = {}
for i, d in enumerate(PD):
    info = json.loads((d / "run.json").read_text())
    leg, rows = info["leg"], jl(d / "runs.jsonl")
    rejudged = p_rejudged(d, rows)
    require([x["run"] for x in PF["legs"][leg].get("rejudged", [])] == rejudged,
            f"E-RQ5-PERF {leg}: re-judged runs in the summary = {rejudged or 'none'}")
    E = PF["legs"][leg]
    meas = [r for r in rows if not r.get("warmup")]
    require(info["vtop"]["commit"].startswith(BUILD) and info["vtop"]["version"] == VERSION
            and len(rows) == E["runs"] and len(meas) == E["measured"] == E["passing"] and all(r["pass"] for r in meas)
            and E["warmup_runs"] == len(rows) - len(meas) == 4,
            f"E-RQ5-PERF {leg}: vtop-engine {VERSION}; {len(meas)}/{len(meas)} measured runs pass (4 warm-up runs excluded)")
    require(close(E["rtt_sink_ms_median"]["start"], info["rtt_start_sink"]["median_ms"])
            and close(E["rtt_sink_ms_median"]["end"], info["rtt_end_sink"]["median_ms"]),
            f"E-RQ5-PERF {leg}: sink-to-S3 RTT {info['rtt_start_sink']['median_ms']} ms (median of 20 handshakes)")
    nonfault = [r for r in meas if r["type"] in ("tput", "live", "kill")]
    require(all(not r["oracle"]["unsafe_final"] and not r["oracle"]["lost_committed_records"] and r["oracle"]["complete"]
                for r in nonfault) and E["nonfault_unsafe"] == 0 == E["nonfault_lost_committed_records"] == E["nonfault_incomplete"],
            f"E-RQ5-PERF {leg}: {len(nonfault)} no-fault runs (tput, live, kill): oracle complete, 0 unsafe, 0 lost committed")
    poll = info["measurement"]["commit_poll_s"]
    cells = defaultdict(list)
    for r in meas:
        cells[(r["type"], r["config"])].append(r)
    recomputed = 0
    for r in meas:
        if r["type"] not in ("tput", "kill"):
            continue
        x = p_series(d, r, poll)
        ok = all(close(x[nm][0], r["throughput"][nm]["mib_s"], 5e-4) for nm in ("committed", "archived", "done"))
        if r["type"] == "tput":
            ok &= close(x["cpu_s_per_gib"], r["throughput"]["cpu_s_per_gib"], 5e-4) and close(x["cores"], r["throughput"]["cpu_cores_window"], 5e-4)
        else:
            ok &= close(x["ready_s"], r["recovery"]["ready_s"], 5e-4) and close(x["first_commit_after_s"], r["recovery"]["first_commit_after_s"], 5e-4)
        assert ok, f"E-RQ5-PERF {r['run']}: series recomputation differs"
        pruns[(leg, r["run"])] = x
        recomputed += 1
    require(recomputed == sum(len(v) for (t, _), v in cells.items() if t in ("tput", "kill")),
            f"E-RQ5-PERF {leg}: committed/archived/done MiB/s, CPU s/GiB and kill recovery of {recomputed} runs recomputed "
            "from the observer series")
    k = 100000 * (i + 1)
    vals = lambda t, c, f: [f(pruns[(leg, r["run"])]) if (leg, r["run"]) in pruns else f(r) for r in cells[(t, c)]]  # noqa: E731
    for c in [c for c in PORDER if ("tput", c) in cells]:
        e = E["tput"][c]
        ok = close(e["done_mib_s"], fci(vals("tput", c, lambda x: x["done"][0]), 500 + k))
        ok &= close(e["committed_mib_s"], fci(vals("tput", c, lambda x: x["committed"][0]), 1000 + k))
        ok &= close(e["archived_mib_s"], fci(vals("tput", c, lambda x: x["archived"][0]), 2000 + k))
        ok &= close(e["cpu_s_per_gib"], fci(vals("tput", c, lambda x: x["cpu_s_per_gib"]), 3000 + k))
        ok &= close(e["cpu_cores_median"], round(float(np.median(vals("tput", c, lambda x: x["cores"]))), 4))
        ok &= close(e["peak_anon_mib_median"], round(float(np.median([r["sink"]["summary"]["peak_anon_bytes"] / 2**20
                                                                       for r in cells[("tput", c)]])), 4))
        require(ok and e["runs"] == len(cells[("tput", c)]),
                f"E-RQ5-PERF {leg} tput/{c}: {e['runs']} runs; done, committed, archived MiB/s, CPU s/GiB [CI], cores, peak memory")
        k += 1
    ref = vals("tput", PREF, lambda x: x["done"][0])
    so = vals("tput", "vtop-size-only", lambda x: x["done"][0])
    ref_cpu = vals("tput", PREF, lambda x: x["cpu_s_per_gib"])
    for c in [c for c in PORDER if ("tput", c) in cells]:
        e, mine = E["tput"][c], vals("tput", c, lambda x: x["done"][0])
        ok = True
        if c != PREF:
            ok &= close(e["done_vs_ref_pct"], fpct(mine, ref, 4000 + k))
            k += 1
            ok &= close(e["cpu_per_gib_vs_ref_pct"], fpct(vals("tput", c, lambda x: x["cpu_s_per_gib"]), ref_cpu, 4500 + k))
            k += 1
        if c.startswith("vtop-") and c != "vtop-size-only":
            ok &= close(e["done_vs_size_only_pct"], fpct(mine, so, 5000 + k))
            k += 1
        require(ok, f"E-RQ5-PERF {leg} tput/{c}: change vs store SHA-256 (done, CPU/GiB) and vs size-only [CI]")
    for c in [c for c in PORDER if ("live", c) in cells]:
        e, rs = E["live"][c], cells[("live", c)]
        ok = True
        for comp in ("end_to_end_s", "object_visible_s", "commit_s"):
            for q in ("p50", "p90", "p99", "p100"):
                want = fci([r["latency"][comp][q] for r in rs], 6000 + k)
                if f"{comp}_{q}" in e:
                    ok &= close(e[f"{comp}_{q}"], want)
                k += 1
        # the stored per-run percentiles agree with the stored every-100th-record sample (all records)
        for r in rs:
            smp = json.load(gzip.open(d / "latency" / f"{r['run']}.json.gz"))["every_100th_end_to_end_s"]
            ok &= abs(float(np.median(smp)) - r["latency"]["end_to_end_all_records_s"]["p50"]) <= 0.05
        require(ok and e["missing_records"] == 0 == sum(r["latency"]["end_to_end_s"]["missing"] for r in rs),
                f"E-RQ5-PERF {leg} live/{c}: p50/p90/p99/max latency [CI] recomputed; per-run p50 matches its record sample; 0 missing")
    for c in [c for c in PORDER if ("kill", c) in cells]:
        e, rs = E["kill"][c], cells[("kill", c)]
        ok = True
        for m in ("ready_s", "first_commit_after_s", "first_object_after_s", "resteady_s", "pre_kill_mib_s"):
            xs = [pruns[(leg, r["run"])][m] if m in ("ready_s", "first_commit_after_s") else r["recovery"][m] for r in rs]
            xs = [v for v in xs if v is not None]
            if m in e:
                ok &= close(e[m], fci(xs, 7000 + k))
            k += 1
        ok &= e["duplicate_records"] == [r["oracle"]["duplicate_records"] for r in rs]
        ok &= e["complete"] == len(rs) == sum(bool(r["oracle"]["complete"]) for r in rs)
        require(ok, f"E-RQ5-PERF {leg} kill/{c}: ready, first commit [CI] recomputed; duplicates "
                    f"{[r['oracle']['duplicate_records'] for r in rs]}; complete")
    if leg == "us-east-1":
        band = poll + 0.1
        for fk in ("corrupt", "lost"):
            for c in [c for c in PORDER if (fk, c) in cells]:
                rs, e = cells[(fk, c)], E["faults"][f"{fk}/{c}"]
                cls = []
                for r in rs:  # the analyzer's rule, re-applied to the stored times
                    f = r["fault"]
                    td, tv, te = f["t_damaged"], f["t_visible"], f["t_commit_enter"]
                    cls.append("commit_before_object_visible" if te is not None and tv is not None and te < tv else
                               "damage_before_commit" if te is None or td < te - band else
                               "damage_after_commit" if td >= te else "ambiguous_within_one_poll")
                ok = cls == [r["fault"]["damage_vs_commit"] for r in rs] and e["classes"] == dict(Counter(cls))
                comp = [r for r, k_ in zip(rs, cls) if k_ in ("damage_before_commit", "commit_before_object_visible")]
                ok &= e["unsafe_trials"] == sum(bool(r["oracle"]["unsafe_final"]) for r in rs)
                ok &= e["rq4_comparable_trials"] == len(comp) and e["unsafe_trials_rq4_comparable"] == sum(bool(r["oracle"]["unsafe_final"]) for r in comp)
                ok &= e["lost_committed_records"] == [r["oracle"]["lost_committed_records"] for r in rs] and e["complete"] == 0
                if c.startswith("vtop-"):
                    vv = ["before_verification" if r["fault"]["t_damaged"] < r["fault"]["vtop_verified_at"] else "after_verification" for r in rs]
                    ok &= e["vtop_vs_verification"] == dict(Counter(vv))
                    ok &= e["damage_before_verification_ms"] == [round((r["fault"]["vtop_verified_at"] - r["fault"]["t_damaged"]) * 1000, 1)
                                                                 for r, v in zip(rs, vv) if v == "before_verification"]
                    ok &= e["vtop_post_scrub_rc"] == [r["fault"]["vtop_post_scrub_rc"] for r in rs]
                require(ok and len(rs) == 5, f"E-RQ5-PERF faults {fk}/{c}: 5 trials, classes {dict(Counter(cls))} re-derived "
                        f"from the measured times; unsafe {e['unsafe_trials']}, RQ4-comparable {len(comp)}")
    if i == 0:
        pcells0 = cells
    else:
        pcells1 = cells
# distance effect: far leg (Sydney) vs us-east-1, analyzer seeds 9000/9500 + index
for j, c in enumerate([c for c in PORDER if ("tput", c) in pcells1 and ("tput", c) in pcells0]):
    far = [pruns[("ap-southeast-2", r["run"])]["done"][0] for r in pcells1[("tput", c)]]
    near = [pruns[("us-east-1", r["run"])]["done"][0] for r in pcells0[("tput", c)]]
    lx = [r["latency"]["end_to_end_s"]["p50"] for r in pcells1[("live", c)]]
    ly = [r["latency"]["end_to_end_s"]["p50"] for r in pcells0[("live", c)]]
    de = PF["distance_effect"][c]
    require(close(de["done_far_vs_near_pct"], fpct(far, near, 9000 + j)) and close(de["live_p50_far_minus_near_s"], fci(lx, 9500 + j, other=ly)),
            f"E-RQ5-PERF distance effect {c}: Sydney vs us-east-1 done MiB/s and live p50 [CI]")
PC, PU, PS = PF["claims"], PF["legs"]["us-east-1"], PF["legs"]["ap-southeast-2"]
nf = []
for d in PD:  # the re-judged oracle replaces the on-VM one (p_rejudged checked it above)
    rjd = {x["run"]: x["rejudged_oracle"] for x in (json.loads(f.read_text()) for f in d.parent.glob("rejudge-*.json"))}
    for r in jl(d / "runs.jsonl"):
        if r["run"] in rjd:
            r["oracle"], r["pass"] = rjd[r["run"]], True
        if not r.get("warmup") and r["type"] in ("tput", "live", "kill"):
            nf.append(r)
require(len(nf) == 103 and all(r["pass"] and r["oracle"]["complete"] and not r["oracle"]["unsafe_final"] for r in nf)
        and PU["measured"] + PS["measured"] == 143,
        "E-RQ5-PERF: 103 runs without storage faults (65 + 38) pass the oracle, none re-judged (v0.10.4: one Vector run), 0 unsafe; 143 measured runs")
dn = lambda e, c: e["tput"][c]["done_mib_s"][0]  # noqa: E731
require([round(dn(PU, c), 2) for c in PORDER] == [34.39, 34.97, 33.64, 33.62, 37.91, 9.49, 4.83]
        and [round(dn(PS, c), 2) for c in PORDER if c in PS["tput"]] == [34.27, 35.41, 31.11, 23.47, 9.61, 4.83]
        and round(PC["rtt_ms"]["ap-southeast-2"]) == 204 and PC["rtt_ms"]["us-east-1"] < 1,
        "E-RQ5-PERF: done MiB/s us-east-1 34.39/34.97/33.64/33.62 (VTOP), 37.91/9.49/4.83 (sinks); Sydney (204 ms) 34.27/35.41/31.11, "
        "23.47/9.61/4.83 (v0.10.4: VTOP store 23.09 / 7.09, Confluent 37.82 / 25.90)")
require(round(dn(PU, "confluent") / dn(PU, PREF), 2) == 1.08 == PC["confluent_over_vtop_store"]["us-east-1"]
        and round(dn(PS, "confluent") / dn(PS, PREF), 2) == 0.66 == PC["confluent_over_vtop_store"]["ap-southeast-2"]
        and round(dn(PS, PREF) / dn(PS, "confluent"), 1) == 1.5
        and [round(dn(e, "vector") / dn(e, PREF), 2) for e in (PU, PS)] == [0.27, 0.27] and PC["faster_than_vtop_store_resolved"]
        == {"us-east-1": ["confluent"], "ap-southeast-2": []}
        and PC["slower_than_vtop_store_resolved"] == {"us-east-1": ["vector", "fluentbit"], "ap-southeast-2": ["confluent", "vector", "fluentbit"]},
        "E-RQ5-PERF: Confluent 1.08x VTOP store SHA-256 in-region (resolved faster), 0.66x from Sydney (VTOP 1.5x, resolved faster "
        "than every sink); Vector 0.27x in both legs (v0.10.4: 1.64x / 3.65x, Vector 1.32x from Sydney)")
so_ = [PU["tput"]["vtop-size-only"]["done_vs_ref_pct"], PS["tput"]["vtop-size-only"]["done_vs_ref_pct"]]
require(round(so_[0][0], 1) == -1.6 and so_[0][1] < 0 < so_[0][2] and round(so_[1][0], 1) == -3.2 and so_[1][1] < 0 < so_[1][2]
        and [round(dn(e, "confluent") / dn(e, "vtop-size-only"), 2) for e in (PU, PS)] == [1.1, 0.68],
        "E-RQ5-PERF: size-only -1.6% / -3.2% vs store SHA-256, both unresolved; Confluent 1.10x / 0.68x size-only "
        "(v0.10.4: +6.4% unresolved / +22.7% resolved; 1.54x / 2.98x)")
cpu = {leg: {c: e["tput"][c]["cpu_s_per_gib"][0] for c in e["tput"]} for leg, e in PF["legs"].items()}
require(all(min(v, key=v.get).startswith("vtop-") and all(v[PREF] < v[c] for c in PSINKS)
            and all(PF["legs"][leg]["tput"][c]["cpu_per_gib_vs_ref_pct"][1] > 0 for c in PSINKS)
            for leg, v in cpu.items()) and [round(cpu[l][PREF], 1) for l in cpu] == [22.9, 23.1]
        and [round(cpu["us-east-1"][c], 1) for c in PSINKS] == [53.2, 205.7, 26.4],
        "E-RQ5-PERF: VTOP lowest CPU per GiB in both legs (store SHA-256 22.9 / 23.1 s; Confluent 53.2, Vector 205.7, "
        "Fluent Bit 26.4), each sink resolved above VTOP store SHA-256 (v0.10.4: 24.0; 53.1, 203.8, 26.3)")
mem = {leg: {c: e["tput"][c]["peak_anon_mib_median"] for c in e["tput"]} for leg, e in PF["legs"].items()}
require(all(min(v, key=v.get) == "fluentbit" and v["confluent"] > 1100 and v["vector"] > 550 for v in mem.values())
        and [round(min(v for c, v in mem["us-east-1"].items() if c.startswith("vtop-"))),
             round(max(v for c, v in mem["us-east-1"].items() if c.startswith("vtop-")))] == [210, 240]
        and [round(min(v for c, v in mem["ap-southeast-2"].items() if c.startswith("vtop-"))),
             round(max(v for c, v in mem["ap-southeast-2"].items() if c.startswith("vtop-")))] == [318, 353]
        and [round(mem[l]["fluentbit"]) for l in ("us-east-1", "ap-southeast-2")] == [124, 142]
        and [round(mem[l]["confluent"]) for l in ("us-east-1", "ap-southeast-2")] == [1172, 1122],
        "E-RQ5-PERF: peak memory VTOP 210-240 MiB in-region, 318-353 MiB from Sydney; Fluent Bit smallest (124/142), "
        "Confluent 1,172/1,122 MiB (v0.10.4: VTOP 207-235)")
p50 = PC["live_p50_s"]
require([round(p50["us-east-1"][c], 2) for c in (PREF, "confluent", "vector", "fluentbit")] == [2.83, 2.5, 5.17, 3.16]
        and [round(p50["ap-southeast-2"][c], 2) for c in (PREF, "confluent", "vector", "fluentbit")] == [4.58, 4.2, 6.39, 4.43],
        "E-RQ5-PERF: live p50 VTOP 2.83 / 4.58 s; Confluent lower (2.50 / 4.20), Fluent Bit 3.16 / 4.43, Vector 5.17 / 6.39 "
        "(v0.10.4: VTOP 2.70 / 4.70)")
fc = PC["kill_first_commit_s"]
KD = PC["kill_duplicate_records"]
require(all(min(v, key=v.get) == PREF for v in fc.values()) and [round(fc[l][PREF], 1) for l in fc] == [2.7, 2.9]
        and KD["us-east-1"][PREF] == [0, 0, 0] and KD["ap-southeast-2"][PREF] == [118318, 0]
        and all(v == [0] * len(v) for leg in KD for c, v in KD[leg].items() if c == "confluent")
        and KD["us-east-1"]["fluentbit"] == [0, 0, 35730] and KD["ap-southeast-2"]["fluentbit"] == [0, 0]
        and max(max(KD[l]["vector"]) for l in fc) == 360000 and PC["kill_complete_all"],
        "E-RQ5-PERF: after a SIGKILL VTOP commits first (2.7 / 2.9 s); one of its five kill trials (Sydney) re-archived "
        "118,318 records; Vector up to 360,000, Fluent Bit 35,730 in one trial, Confluent 0 (v0.10.4: VTOP 1.7 / 5.6 s, 0; Vector 240,000)")
require(PC["fault_sinks_trials"] == PC["fault_sinks_unsafe"] == 30 and PC["fault_sinks_rq4_comparable"] == PC["fault_sinks_unsafe_rq4_comparable"] == 28
        and PC["fault_sinks_lost_committed_per_trial_range"] == [40000, 42991],
        "E-RQ5-PERF faults: the three sinks committed past the damaged object in 30/30 trials (28/28 RQ4-comparable; v0.10.4: 26/26), losing 40,000-42,991 committed records each")
require(PC["fault_vtop_trials"] == 10
        and PC["fault_vtop_vs_verification"] == {"after_verification": 10}
        and PC["fault_vtop_damage_before_verification_ms"] == [] and PC["fault_vtop_scrub_flagged"] == 10
        and PC["fault_vtop_unsafe_final"] == 10
        and PC["fault_vtop_audit_coverage_flagged"] == {"corrupt/vtop-blake3-readback": 0, "lost/vtop-blake3-readback": 5},
        "E-RQ5-PERF faults: VTOP damage after its logged verification in 10/10 (v0.10.4: 8/10, 2 within 6-18 ms before); "
        "scrub flagged 10/10; audit-coverage flagged the 5 deletions only")

# ============================================================================== tables and figures
T = {p.name: p.read_text() for p in TAB.glob("*.tex")}
require(all(t.startswith("% generated by research/analysis/scripts/analyze.py") and "(--set v0111)" in t.splitlines()[0]
            for t in T.values()) and len(T) == 20, "tables: 20 v0.11.1 tables, each stamped --set v0111")
require("\\sysname{} store SHA-256 & 35.0 & 35.4 & 22.9 & 2.83 & 2.7 & 0 \\\\" in T["rq5_perf.tex"]
        and "Confluent S3 Sink & 37.9 & 23.5 & 53.2 & 2.50 & 49.7 & 0 \\\\" in T["rq5_perf.tex"]
        and "Vector & 9.5 & 9.6 & 205.7 & 5.17 & 10.5 & 360{,}000 \\\\" in T["rq5_perf.tex"]
        and "Fluent Bit & 4.8 & 4.8 & 26.4 & 3.16 & 45.3 & 35{,}730 \\\\" in T["rq5_perf.tex"]
        and T["rq5_perf_faults.tex"].count("after 5, before 0; scrub 5/5") == 2 and T["rq5_perf_tput.tex"].count("\\sysname{}") == 7
        and T["rq5_perf_kill.tex"].count("132{,}571, 360{,}000, 240{,}000") == 1
        and T["rq5_perf_kill.tex"].count("118{,}318, 0") == 1, "table rq5_perf: VTOP, Confluent, Vector rows; supplement tables")
require("+ ledger & Forgery, MAC off (1) & -- & S, V, V$_\\ell$, R \\\\" in T["rq5_tamper.tex"]
        and "+ key & Forgery, leaked key (2) & S$^r$, V$^r$, R$^r$ & S, V, R \\\\" in T["rq5_tamper.tex"]
        and "Key holder & Rollback to an older valid manifest (versioned and unversioned) (2) & S, R & V, V$_\\ell$ \\\\"
        in T["rq5_tamper_grouped.tex"]
        and T["rq5_tamper_full.tex"].count("\\texttt{") == 55, "table rq5_tamper: limit rows; full table has 55 cases")
require(T["rq5_scale_steps.tex"].count("sha256-store") == 40 and T["rq5_scale_steps.tex"].count("size-only") == 5
        and all(f"{sid} & " in T["rq5_scale_steps.tex"] for sid in scsv),
        "table rq5_scale_steps: 45 measured steps (40 scale, 5 size-only control)")
require("8 & 1372.1 [1330.5, 1416.7] & 1.00 [0.94, 1.05] & 0.7 [-4.5, 4.9] & 404 (593) & 0/0 & 0/80 \\\\" in T["rq5_scale.tex"],
        "table rq5_scale: N = 8 row")
require("power-loss & 10 & 80 & 0 & 10/10 & 0 [0,0] & 0.0\\% \\\\" in T["rq1_crash.tex"]
        and "kafka-hdfs-p4 & 6 & 24 & 0 & 6/6" in T["rq1_crash.tex"], "table rq1_crash: power-loss and Kafka rows")
require("Protocol & 2 & 5 & 353--2,356,152 & 0 & -- \\\\" in T["rq1_model.tex"]
        and "No hold-back & 2 & 2 & 73--393 & 2 & 73 \\\\" in T["rq1_model.tex"], "table rq1_model: v010 rows")
require("No hand-back & 1--2 & 11 & 25--2,902 & 7 & 41 \\\\" in T["rq1_model.tex"]
        and "No read-order & 1--2 & 11 & 25--657,353 & 0 & -- \\\\" in T["rq1_model.tex"],
        "table rq1_model: rule-ablation rows (no hand-back, no read-order) generated from the ablation run")
require("M1 object byte flip & 4/4 & 4/4 & 0/4 \\\\" in T["rq2_tamper.tex"], "table rq2_tamper: same-size flip row")
require(all(x in T["rq1_model.tex"] for x in (
            "\\multicolumn{6}{@{}l}{\\emph{Pipelined path}$^d$ ($W$ batches of a unit in flight)} \\\\",
            "Protocol & 1 & 7 & 28--44,861 & 0 & -- \\\\", "Protocol & 2 & 10 & 112--10,302,437 & 0 & -- \\\\",
            "Protocol & 3 & 3 & 823,363--1,505,458 & 0 & -- \\\\", "Rows by task$^e$ & 1 & 8 & 28--44,861 & 0 & -- \\\\",
            "Rows by task$^e$ & 2 & 8 & 121--1,609 & 6 & 121 \\\\", "Refused hand-back$^b$ & 2 & 1 & 278 & 1 & 278 \\\\",
            "No hand-back & 1--2 & 15 & 28--4,924 & 9 & 46 \\\\", "No front-only commit & 1--2 & 15 & 28--45,131 & 8 & 28 \\\\",
            "No hold (superseding) & 1--2 & 15 & 28--44,861 & 5 & 131 \\\\")),
        "table rq1_model (Table S5): v011 pipelined-path rows generated from the v011 sweep and rule ablation")

require("\\sysname & 0/10 & 0/10 & 0/5 & 0 & 25/25 & 0 \\\\" in T["rq4_baselines.tex"], "table rq4: VTOP row")
require("HDFS & t4g.large & 179.3 [176.9, 183.5] & -2.6\\% [-5.6, 0.8] & -4.9\\% [-8.4, -3.2] \\\\" in T["rq5_cost.tex"],
        "table rq5_cost: HDFS re-check row")
require("Sydney & 201 & 18.58 & -19.7\\% [-28.5, -5.5] & -39.5\\% [-42.9, -34.1] & 4.1 \\\\" in T["rq5_wan.tex"], "table rq5_wan: Sydney row")
F = RES / "analysis/v0111/figures"
require(all((F / n).exists() for n in ("rq1-duplicates.pdf", "rq3-throughput.pdf", "rq3-stages.pdf", "rq3-batchsize.pdf",
                                       "rq5-cost.pdf", "rq5-wan.pdf")), "figures: six v0.11.1 PDFs")

# ============================================================================== manuscript (both versions, D18)
# The paper's numbers, checked against the values recomputed above (as verify_manuscript_data.py did for v0.7.0):
# every listed number is formatted from summary.json, whose fields the checks above recomputed from the run files.
# Comments are stripped and whitespace is collapsed before matching; installed tables must equal analysis/v0111/tables.
def _tex(root: Path, files):
    out = []
    for f in files:
        for line in (root / f).read_text().splitlines():
            out.append(re.sub(r"(?<!\\)%.*$", "", line))
    return re.sub(r"\s+", " ", " ".join(out))
MS = {"12p": ROOT / "paper", "10p": ROOT / "paper/tnsm-10page"}
SECS = ["main.tex"] + [f"sections/{n}.tex" for n in ("01_introduction", "03_system_model", "04_protocol", "05_correctness",
                                                    "06_implementation", "07_experiments", "08_discussion", "09_conclusion")]
PAPER = {k: _tex(v, SECS) for k, v in MS.items()}
SUPP = {k: _tex(v, ["supplemental/supplemental.tex"]) for k, v in MS.items()}
f1 = lambda x: f"{x:.1f}"  # noqa: E731
P5, PW, PCs, SCc = S["rq5_perf"], S["rq5_wan"], S["rq5_cost"], S["rq5_scale"]
Q3 = S["rq3"]["throughput_drop_vs_size_only_ci"]
_COMP = ["sha256", "blake3", "sha256+mac"]
rbm = [-PCs["t4g.medium"]["cells"][d]["blake3-readback"]["change_vs_size_only_pct"][0] for d in ("ssh", "bgl", "hdfs")]
wr = {g: -PW["regions"][g]["native"]["blake3-readback"]["vs_size_only_pct"][0] for g in PW["regions_by_rtt"]}
ws = {g: -PW["regions"][g]["native"]["sha256-store"]["vs_size_only_pct"][0] for g in PW["regions_by_rtt"]}
dnv = lambda leg, c: P5["legs"][leg]["tput"][c]["done_mib_s"][0]  # noqa: E731
BOTH = [
    "release~v0.11.1 (commit \\texttt{a7b4491})",                                         # Section VI (C55: the one place the release is named)
    f"{tot('kills')} random kills and {tot('outages')}",                                    # RQ1
    f"{pl['power_cuts_dropping_commits']} of {pl['power_cuts']} cuts removed committed ledger transactions "
    f"({pl['power_cut_dropped_commits_total']} in all",
    "first commit came " + "--".join(f1(x) for x in WC["partition_first_commit_after_restore_s_range"]) + "\\,s",
    "drained in " + "--".join(f1(x) for x in WC["sigkill_restart_drain_s_range"]) + "\\,s",
    "--".join(f1(x) for x in WC["loss5_x_native_range"]) + "$\\times$",
    f"by {min(Q3[d][v][0] for d in ('bgl', 'hdfs') for v in _COMP)}--{max(Q3[d][v][0] for d in ('bgl', 'hdfs') for v in _COMP)}\\%",
    f"by {Q3['bgl']['sha256-nocomp'][0]}--{Q3['hdfs']['sha256-nocomp'][0]}\\% without",
    f"was {min(rbm[1:]):.1f}--{max(rbm[1:]):.1f}\\% slower than size-only",
    f"4.9\\% on HDFS on a \\texttt{{t4g.large}}" if round(-PCs["t4g.large"]["cells"]["hdfs"]["blake3-readback"]["change_vs_size_only_pct"][0], 1) == 4.9 else "MISSING",
    f"from {f1(SCc['per_n']['1']['aggregate_mib_s'][0])} to {SCc['per_n']['8']['aggregate_mib_s'][0]:,.1f}".replace(",", "{,}") + "\\,MiB/s",
    "efficiency " + f"{SCc['claims']['efficiency_n8'][0]:.2f}, 95\\% CI {SCc['claims']['efficiency_n8'][1]:.2f}--{SCc['claims']['efficiency_n8'][2]:.2f}",
    f"within {max(abs(x) for x in SCc['claims']['per_engine_change_point_range']):.1f}\\% of one engine's",
    f"peak of {SCc['claims']['peak_s3_attempts_per_s_n8']} requests per second",
    f"from {wr['eu-west-1']:.1f}\\% in Ireland to {wr['sa-east-1']:.1f}, {wr['ap-northeast-1']:.1f}, and {wr['ap-southeast-2']:.1f}\\%",
    f"cost {ws['ap-northeast-1']:.1f}\\% in Tokyo and {ws['ap-southeast-2']:.1f}\\% in Sydney",
    f"{dnv('us-east-1', PREF):.1f}\\,MiB/s in-region and {dnv('ap-southeast-2', PREF):.1f}\\,MiB/s from Sydney",
    f"{PC['confluent_over_vtop_store']['us-east-1']:.2f}$\\times$", f"{PC['confluent_over_vtop_store']['ap-southeast-2']:.2f}$\\times$",
    f"{PC['vector_over_vtop_store']['us-east-1']:.2f}$\\times$",
    f"(+{P5['distance_effect'][PREF]['done_far_vs_near_pct'][0]:.1f}\\%, unresolved) but cost Confluent "
    f"{-P5['distance_effect']['confluent']['done_far_vs_near_pct'][0]:.0f}\\%",
    f"{PC['cpu_s_per_gib']['us-east-1'][PREF]:.1f}\\,s in-region; Fluent Bit {PC['cpu_s_per_gib']['us-east-1']['fluentbit']:.1f}, "
    f"Confluent {PC['cpu_s_per_gib']['us-east-1']['confluent']:.1f}, Vector {PC['cpu_s_per_gib']['us-east-1']['vector']:.1f}",
    f"at most {max(v for c, v in PC['peak_anon_mib']['us-east-1'].items() if c.startswith('vtop-')):.0f}\\,MiB of memory in-region "
    + f"(Confluent {PC['peak_anon_mib']['us-east-1']['confluent']:,.0f}".replace(",", "{,}")
    + f"\\,MiB, Fluent Bit {PC['peak_anon_mib']['us-east-1']['fluentbit']:.0f}\\,MiB)",
    f"within {PC['kill_first_commit_s']['us-east-1'][PREF]:.1f}\\,s",
    f"{max(PC['kill_duplicate_records']['ap-southeast-2'][PREF]):,} records".replace(",", "{,}"),
    f"up to {max(max(v) for v in (PC['kill_duplicate_records'][l]['vector'] for l in PC['kill_duplicate_records'])):,}".replace(",", "{,}"),
    f"Sydney ({round(PC['rtt_ms']['ap-southeast-2'])}\\,ms)",
    "10{,}302{,}437", "4.19\\,MB range",                          # Section V (v011 model, finding); C57: the 121-state count is in Table S5
    ", ".join(str(round(PW["regions"][g]["rtt_ms_per_run_median"])) for g in PW["regions_by_rtt"][1:3]) + ", and "
    + str(round(PW["regions"]["ap-southeast-2"]["rtt_ms_per_run_median"])) + "\\,ms",
]
ONLY12 = [f"{p50['us-east-1'][PREF]:.2f}\\,s in-region and {p50['ap-southeast-2'][PREF]:.2f}\\,s from Sydney",
          f"(Confluent's ({p50['us-east-1']['confluent']:.2f} and {p50['ap-southeast-2']['confluent']:.2f}\\,s)".replace("(Confluent's (", "Confluent's ("),
          f"{PC['kill_first_commit_s']['us-east-1']['vector']:.1f}--{PC['kill_first_commit_s']['ap-southeast-2']['vector']:.1f}\\,s",
          f"Fluent Bit {max(max(v) for v in (PC['kill_duplicate_records'][l]['fluentbit'] for l in PC['kill_duplicate_records'])):,}".replace(",", "{,}")]
ABSTRACT = ["round trips of 66--201\\,ms" if [round(x) for x in WC["rtt_ms_range"]] == [66, 201] else "MISSING",
            f"by {min(rbm):.0f}--{max(rbm):.0f}\\% in-region and up to {max(wr.values()):.0f}\\%"]
SUPPL = ["\\sysname~0.11.1 release (commit \\texttt{a7b4491})",
         f"{min(ou):.1f}--{max(ou):.1f}\\,ms and a manifest write {min(mu):.1f}--{max(mu):.1f}\\,ms",
         f"by {min(Q3['ssh'][v][0] for v in _COMP)}--{max(Q3['ssh'][v][0] for v in _COMP)}\\% on SSH",
         f"from {round(bw['1'][0])} to {round(bw['64'][0])}\\,MiB/s",
         f"{round(min(cm), 1)}--{round(max(cm), 1)}\\,ms for compression, and {round(min(nc), 1)}--{round(max(nc), 1)}\\,ms",
         f"({round(min(pst))}--{round(max(pst))}\\,s)",
         f"uploads used {round(100 * min(WC['tc2_store_of_cap_range'][0], WC['cap2_store_of_cap_range'][0]))}--"
         f"{round(100 * max(WC['tc2_store_of_cap_range'][1], WC['cap2_store_of_cap_range'][1]))}\\% of the link",
         f"{WC['readback_drain_tc2_over_cap2_range'][0]:.1f}--{WC['readback_drain_tc2_over_cap2_range'][1]:.1f}$\\times$ sooner",
         f"{tot('manifests'):,}".replace(",", "{,}") + " manifests",
         f"reached {CS['per_engine_mib_s'][0]:.1f}\\,MiB/s (95\\% CI {CS['per_engine_mib_s'][1]:.1f}--{CS['per_engine_mib_s'][2]:.1f})",
         f"about {SS['per_n']['8']['per_engine_cores_median']:.2f} cores",
         f"at least {100 * min(SS['per_n'][n]['window_overlap_fraction_min'] for n in SS['per_n']):.1f}\\%",
         "(" + ", ".join(f"{SS['per_n'][n]['ena_allowance_exceeded_sum']:,}".replace(",", "{,}") for n in ("1", "2", "4"))
         + ", and " + f"{SS['per_n']['8']['ena_allowance_exceeded_sum']:,}".replace(",", "{,}") + " shaping events",
         f"median TCP handshake to S3 {round(PC['rtt_ms']['ap-southeast-2'])}\\,ms",
         f"reached {dnv('us-east-1', 'vtop-sha256-gzip6'):.1f}\\,MiB/s in-region",
         "after it in all ten trials", "7.1--13.6"]
OLD = ["0.10.4 release", "be5b419", "323 random kills", "16.3--19.3", "23.0--36.4", "1.6--3.7", "stop-and-wait",
       "pipelining is planned", "three-fifths", "though none was observed", "without a duplicate", "66--196", "46.1--49.7",
       "369.3", "6.9--11.1", "18.2--23.5", "only Sydney"]
for v in MS:
    miss = [x for x in BOTH + (ONLY12 if v == "12p" else []) if x not in PAPER[v]]
    require(not miss, f"manuscript {v}: every v0.11.1 number of Sections I-IX and the abstract is present {miss}")
    require(all(x in PAPER[v] for x in ABSTRACT), f"manuscript {v}: abstract numbers")
    misss = [x for x in SUPPL if x not in SUPP[v]]
    require(not misss, f"manuscript {v}: supplement numbers {misss}")
    left = [x for x in OLD if x in PAPER[v] or x in SUPP[v]]
    require(not left, f"manuscript {v}: no v0.10.4 number or claim left outside comments {left}")
    FIG3 = ("draws three of the counterexamples", "with rows written by the upload tasks ($W=2$ in flight), recovery commits "
            "past a range that has no row")
    require(all(x in PAPER[v] + SUPP[v] for x in FIG3) and "draws two of the counterexamples" not in PAPER[v] + SUPP[v],
            f"manuscript {v}: Fig. 3 (12p) / Fig. S6 (10p) caption and callout name the v011 counterexample row (C50)")
    require((MS[v] / "figures/suliman-fig3.pdf").read_bytes()
            == (RES / "analysis/v0111/package/figures/suliman-fig3.pdf").read_bytes()
            == (RES / "analysis/figures/diagram-counterexample.pdf").read_bytes(),
            f"manuscript {v}: installed Fig. 3 equals the packaged diagram (make_paper_diagrams.py, C50 v011 row)")
    require("The lower part of Table~\\ref{tab:s_model_summary} summarizes the second model," in SUPP[v]
            and "$^e$Rows recorded by the upload tasks." in SUPP[v], f"manuscript {v}: supplement introduces the v011 rows of Table S5")
    inst = {p.name: p.read_text() for p in (MS[v] / "tables").glob("rq*.tex")}
    require(all(inst[n] == T[n] for n in inst if n in T) and len([n for n in inst if n in T]) == 19,
            f"manuscript {v}: the 19 installed rq tables equal analysis/v0111/tables")

# ============================================================================== v0.7.0 reproduction
if "--skip-repro" not in sys.argv:
    old = (RES / "analysis/summary.json").read_bytes()
    stamp = json.loads(old)["generated_from_commit"]
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([sys.executable, str(RES / "analysis/scripts/analyze.py"), "--set", "v070", "--out", tmp,
                            "--stamp", stamp], capture_output=True, text=True)
        require(r.returncode == 0 and (Path(tmp) / "summary.json").read_bytes() == old,
                "reproduction: analyze.py --set v070 rebuilds the submitted summary.json byte for byte")

if FAILED:
    print(f"{len(FAILED)} FAILED checks:\n- " + "\n- ".join(FAILED))
    sys.exit(1)
print(f"Verified {len(checks)} v0.11.1 data checks.")
