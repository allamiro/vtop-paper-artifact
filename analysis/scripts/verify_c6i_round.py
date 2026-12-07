#!/usr/bin/env python3
"""Check the c6i.4xlarge benchmark round (vtop-engine v0.11.1, 2026-11-23/24) against its run files.

Run from the repo root:  python3 -I research/analysis/scripts/verify_c6i_round.py

Inputs: research/experiments/rq5-cloud/bench-c6i-v0111/ (copied from the fetched tarballs; sha256 in PROVENANCE.md).
If the tarballs are still under .tmp/v011-aws/, their sha256 is re-checked too.
Checks: (1) the facts H4.4, H3.8, H3.9 and H4.5 (research/hypotheses.md) state, recomputed from the CSV/JSONL files;
(2) every literal the supplement section "Archive, File, and Link Benchmarks on One EC2 Host" quotes is in both supplements
(12p and 10p) and in the mirrors under research/drafts/; (3) the main-text sentence, if present, quotes the same facts.
Exit 0 when every check passes.
"""
import csv
import hashlib
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EV = ROOT / "research/experiments/rq5-cloud/bench-c6i-v0111"
TARBALLS = {  # name -> (path under .tmp/v011-aws, sha256 recorded at fetch)
    "746-store-kills": ("746-store-kills/746-store-kills.tar.gz",
                        "f5a20e46636b9b4a9a218e49963291cd3d76d9815dd03e7d36d040a8c8e13649"),
    "746-time-kills-fault": ("746-time-kills-fault/746-time-kills-fault.tar.gz",
                             "9e74e2a9923c2f598e923a34596a6fb971554d7ce52e5059fca0e0df6910b1d5"),
    "747": ("747/747.tar.gz", "d7ad974c3ab0b802e43694d9591d51bf75a337d25c9543e3b09fb57f46be74de"),
    "748": ("748/748.tar.gz", "d58a845d837d500e384bbc2cceabd1a41d175ab2d705334feadd7b6e88cd1ac4"),
    "nocomp": ("nocomp/nocomp.tar.gz", "5eadd0ade6c0d64444a0ac4ceeae9f3da78b7e94ecdcd9d1938de9cdd8e1bd31"),
}
SUPPS = [
    ROOT / "paper/supplemental/supplemental.tex",
    ROOT / "paper/tnsm-10page/supplemental/supplemental.tex",
    ROOT / "research/drafts/manuscript-tnsm-12p/supplemental/supplemental.tex",
    ROOT / "research/drafts/manuscript-tnsm-10p/supplemental/supplemental.tex",
]
MAINS = [
    ROOT / "paper/sections/07_experiments.tex",
    ROOT / "paper/tnsm-10page/sections/07_experiments.tex",
]

failures = 0
passes = 0


def check(label, ok, detail=""):
    global failures, passes
    if ok:
        passes += 1
    else:
        failures += 1
        print(f"FAIL {label} {detail}")


def rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- tarballs and host
for name, (rel, sha) in TARBALLS.items():
    p = ROOT / ".tmp/v011-aws" / rel
    if p.exists():
        check(f"sha256 {name}", hashlib.sha256(p.read_bytes()).hexdigest() == sha)
    prov = (EV / "PROVENANCE.md").read_text()
    check(f"PROVENANCE names {name} sha256", sha in prov)
for d in ["746-store-kills", "746-time-kills-fault", "747", "748", "nocomp"]:
    env = dict(l.split("=", 1) for l in (EV / d / "host.env").read_text().splitlines() if "=" in l)
    check(f"{d} instance", env["instance_type"] == "c6i.4xlarge")
    check(f"{d} engine", env["engine_ref"] == "v0.11.1"
          and env["engine_sha"] == "a7b4491e5b605551554c13a02978fd6319612b25")
    check(f"{d} AZ", env["availability_zone"] == "us-east-1a")

# ---------------------------------------------------------------- H4.4 (#746)
arch = rows(EV / "746-store-kills/archive.csv") + rows(EV / "746-time-kills-fault/archive.csv")
kills = rows(EV / "746-store-kills/kills.csv") + rows(EV / "746-time-kills-fault/kills.csv")
envs = [json.loads((EV / d / "environment.json").read_text()) for d in ["746-store-kills", "746-time-kills-fault"]]
for e in envs:
    check("746 store", e["store"] == "MinIO (lab build, upstream archived)")
    check("746 run complete", e["run_state"] == "complete")
    check("746 host", e["host_metadata"]["instance_type"] == "c6i.4xlarge")
check("746 all rows ok", all(r["status"] == "ok" for r in arch))
crash = [r for r in arch if r["cell"].startswith("crash-")]
key = lambda r: (r["system"], r["profile"])
systems = sorted({key(r) for r in crash})
check("746 systems", systems == [("connect-lenses", "exactly-once"), ("vector", "acks"),
                                 ("vector", "disk-buffer"), ("vtop", "strong")], str(systems))
for s in systems:
    for k in ["crash-K1", "crash-K2", "crash-K3"]:
        rs = [r for r in crash if key(r) == s and r["cell"] == k]
        check(f"746 {s} {k} runs", len(rs) == 3)
        check(f"746 {s} {k} 100000 expected", all(r["records_expected"] == "100000" for r in rs))
        check(f"746 {s} {k} 3 kills", all(r["kills"] == "3" for r in rs))
        n_kills = [x for x in kills if (x["system"], x["profile"]) == s and x["cell"] == k]
        check(f"746 {s} {k} kills.csv rows", len(n_kills) == 9, str(len(n_kills)))
vt = [r for r in crash if r["system"] == "vtop"]
check("746 vtop 9 kill runs", len(vt) == 9)
for col in ["gaps", "duplicates", "torn_objects", "orphan_objects", "unexpected"]:
    check(f"746 vtop {col} 0", all(r[col] == "0" for r in vt))
check("746 vtop all present", all(r["records_present"] == "100000" for r in vt))
cl = [r for r in crash if r["system"] == "connect-lenses"]
check("746 connect gaps/dups 0", all(r["gaps"] == "0" and r["duplicates"] == "0" for r in cl))
check("746 connect orphans 6", all(r["orphan_objects"] == "6" for r in cl))
check("746 connect version", all(r["system_version"] == "12.1.2" for r in cl))
check("746 vector version", all(r["system_version"] == "0.61.0" for r in crash if r["system"] == "vector"))
check("746 torn 0 everywhere", all(r["torn_objects"] == "0" for r in crash))


def dups(sysname, prof, cell):
    return [int(r["duplicates"]) for r in crash if key(r) == (sysname, prof) and r["cell"] == cell]


def gaps(sysname, prof, cell):
    return [int(r["gaps"]) for r in crash if key(r) == (sysname, prof) and r["cell"] == cell]


check("746 vector acks K2 dups", dups("vector", "acks", "crash-K2") == [51621] * 3)
check("746 vector acks K1/K3 dups 0", dups("vector", "acks", "crash-K1") == [0] * 3
      and dups("vector", "acks", "crash-K3") == [0] * 3)
check("746 vector acks gaps 0", all(r["gaps"] == "0" for r in crash if key(r) == ("vector", "acks")))
db1, db2 = dups("vector", "disk-buffer", "crash-K1"), dups("vector", "disk-buffer", "crash-K2")
check("746 disk-buffer K1 dups", sorted(db1) == [34705, 34711, 34712], str(db1))
check("746 disk-buffer K2 dups", sorted(db2) == [41801, 41963, 44841], str(db2))
check("746 disk-buffer K3 dups 0", dups("vector", "disk-buffer", "crash-K3") == [0] * 3)
check("746 disk-buffer K2 gaps", sorted(gaps("vector", "disk-buffer", "crash-K2")) == [0, 0, 934])
check("746 disk-buffer K1/K3 gaps 0", gaps("vector", "disk-buffer", "crash-K1") == [0] * 3
      and gaps("vector", "disk-buffer", "crash-K3") == [0] * 3)
# verify-fault: no tool read a selected object back, so no byte was flipped
vf = [r for r in arch if r["cell"] == "verify-fault"]
check("746 verify-fault rows", len(vf) == 12)
check("746 verify-fault nothing read back", all(r["corrupted_read_back"] == "0" for r in vf))
# smoke
sm = [r for r in arch if r["cell"] == "smoke"]
check("746 smoke all 10000", all(r["records_present"] == "10000" for r in sm) and len(sm) == 8)
# the record size and topic
for e in envs:
    for c in e["plan"]["cells"]:
        if c["cell"].startswith("crash-"):
            check("746 record size/records", c["variants"] == [{"record_size": 1024, "records": 100000}])
            check("746 partitions", c["params"]["partitions"] == 3)
    check("746 tool limits", e["comparable"]["tool_limits"] == "2 CPUs, 2g, no swap")
    check("746 host 16 vCPUs", e["comparable"]["host_logical_cpus"] == "16")

# ---------------------------------------------------------------- H3.8 (#747)
link = [r for r in rows(EV / "747/link.csv") if r["cell"] == "committed"]
le = json.loads((EV / "747/environment.json").read_text())
check("747 store", le["store"] == "MinIO (lab build, upstream archived)")
check("747 run complete", le["run_state"] == "complete")
lp = le["comparable"]["link_profiles"]["wan100-policed"]
check("747 link profile", lp["shaping_latency_ms"] == 100 and lp["shaping_policer_kbps"] == 10000)
check("747 one row per tool", sorted(r["system"] for r in link) == ["aws-cli", "rclone", "s5cmd", "vtop"])
L = {r["system"]: r for r in link}
check("747 48 files of 20 MiB", all(r["files_expected"] == "48" for r in link)
      and int(L["vtop"]["payload_bytes"]) == 48 * 20 * 2**20)
check("747 vtop 48/48", L["vtop"]["objects_committed"] == "48" and L["vtop"]["status"] == "ok")
check("747 vtop seconds", L["vtop"]["seconds_to_complete"] == "1638.70")
check("747 aws-cli", L["aws-cli"]["objects_committed"] == "48" and L["aws-cli"]["seconds_to_complete"] == "2618.70")
check("747 s5cmd", L["s5cmd"]["objects_committed"] == "48" and L["s5cmd"]["seconds_to_complete"] == "1083.97")
check("747 rclone", L["rclone"]["objects_committed"] == "34" and L["rclone"]["status"] == "failed"
      and L["rclone"]["exit_code"] == "timeout")
check("747 versions", (L["aws-cli"]["system_version"], L["rclone"]["system_version"], L["s5cmd"]["system_version"])
      == ("2.40.3", "1.76.0", "2.3.0"))
check("747 mismatched/extra 0", all(r["objects_mismatched"] == "0" and r["objects_extra"] == "0" for r in link))
check("747 one repetition", all(r["repetition"] == "1" for r in link))

# ---------------------------------------------------------------- H3.9 (nocomp)
nc = [json.loads(l) for l in (EV / "nocomp/results.jsonl").read_text().splitlines() if l.strip()]
check("nocomp 60 rows", len(nc) == 60)
check("nocomp all drained", all(r.get("drained") for r in nc))
cells = {}
for r in nc:
    cells.setdefault((r["placement"], r["build"], r["variant"]), []).append(r)
check("nocomp n=3 per cell", all(len(v) == 3 for v in cells.values()) and len(cells) == 20)


def med(pl, b, v, f):
    return statistics.median(r[f] for r in cells[(pl, b, v)])


tm_size, tm_sha = med("tmpfs", "v0.11.1", "none-nocomp", "mib_per_s"), med("tmpfs", "v0.11.1", "sha256-nocomp", "mib_per_s")
check("nocomp tmpfs W8 size-only 318.86", round(tm_size, 2) == 318.86, str(tm_size))
check("nocomp tmpfs W8 sha256 306.13", round(tm_sha, 2) == 306.13, str(tm_sha))
drop = 100 * (tm_sha - tm_size) / tm_size
check("nocomp tmpfs W8 drop 4.0%", round(drop, 1) == -4.0, f"{drop:.2f}")
cpu_add = med("tmpfs", "v0.11.1", "sha256-nocomp", "cpu_s_per_gib") - med("tmpfs", "v0.11.1", "none-nocomp", "cpu_s_per_gib")
check("nocomp tmpfs W8 +2.1 CPU-s/GiB", round(cpu_add, 1) == 2.1, f"{cpu_add:.3f}")
data_rates = [med("data", "v0.11.1", v, "mib_per_s") for v in ["none-nocomp", "sha256-nocomp", "none-nocomp-w1", "sha256-nocomp-w1"]]
check("nocomp data 142-144 MiB/s", all(142 <= x < 144 for x in data_rates), str(data_rates))
sys_change = {}
for pl in ["data", "tmpfs"]:
    for v in ["none-nocomp-w1", "none-nocomp", "sha256-nocomp-w1", "sha256-nocomp"]:
        a, b = med(pl, "v0.11.0", v, "sys_s_per_gib"), med(pl, "v0.11.1", v, "sys_s_per_gib")
        sys_change[(pl, v)] = 100 * (b - a) / a
data_ch = [sys_change[("data", v)] for v in ["none-nocomp-w1", "none-nocomp", "sha256-nocomp-w1", "sha256-nocomp"]]
tmp_ch = [sys_change[("tmpfs", v)] for v in ["none-nocomp-w1", "none-nocomp", "sha256-nocomp-w1", "sha256-nocomp"]]
check("nocomp data sys -8..-12%", round(-max(data_ch)) == 8 and round(-min(data_ch)) == 12, str(data_ch))
check("nocomp tmpfs sys -6..+3%", round(min(tmp_ch)) == -6 and round(max(tmp_ch)) == 3, str(tmp_ch))
tp_ch = [100 * (med(pl, "v0.11.1", v, "mib_per_s") - med(pl, "v0.11.0", v, "mib_per_s")) / med(pl, "v0.11.0", v, "mib_per_s")
         for pl in ["data", "tmpfs"] for v in ["none-nocomp-w1", "none-nocomp", "sha256-nocomp-w1", "sha256-nocomp"]]
check("nocomp throughput within 1.1% (uncompressed)", all(abs(x) < 1.1 for x in tp_ch), str([round(x, 2) for x in tp_ch]))
bt = (EV / "nocomp/build.txt").read_text()
check("nocomp release archives checked", bt.count(": OK") >= 2)

# ---------------------------------------------------------------- H4.5 (#748)
SP = EV / "748"
env748 = dict(l.split("=", 1) for l in (SP / "host.env").read_text().splitlines() if "=" in l)
check("748 pristine checkout", env748["checkout"] == "pristine")
sp_rows, sp_kills = [], []
for run, n_rows, n_kills in [("spool-hosted-crash-v0111", 40, 100), ("spool-hosted-rotation-v0111", 52, 72)]:
    e = json.loads((SP / run / "environment.json").read_text())
    check(f"748 {run} complete", e["run_state"] == "complete")
    check(f"748 {run} store", e["store"] == "MinIO (lab build, upstream archived)")
    check(f"748 {run} dedicated, 2 CPUs", e["comparable"]["host_class"] == "dedicated"
          and e["comparable"]["tool_limits"] == "2 CPUs, 2g, no swap")
    check(f"748 {run} vtop commit", e["comparable"]["vtop_commit"] == "a7b4491e5b605551554c13a02978fd6319612b25")
    d = e["durability"]
    check(f"748 {run} fluent-bit durability", d["fluent-bit"]["durable"] == {
        "db": "/data/tail.db", "db.sync": "full", "storage.sync": "full", "storage.type": "filesystem"})
    check(f"748 {run} vector profiles", d["vector"]["acks"]["buffer.type"] == "memory"
          and d["vector"]["disk-buffer"]["buffer.type"] == "disk")
    r = rows(SP / run / "spool.csv")
    k = rows(SP / run / "kills.csv")
    check(f"748 {run} rows", len(r) == n_rows, str(len(r)))
    check(f"748 {run} kills.csv rows", len(k) == n_kills, str(len(k)))
    check(f"748 {run} correctness only", all(x["metric_class"] == "correctness" for x in r)
          and not any(x[c] for x in r for c in ["lines_per_sec", "mib_per_sec", "cpu_seconds", "visible_p50_ms"]))
    sp_rows += r
    sp_kills += k
check("748 versions", {(x["system"], x["system_version"]) for x in sp_rows if x["system"] != "vtop"}
      == {("fluent-bit", "5.2.0"), ("vector", "0.61.0")})
check("748 source file only", all(x["source"] == "file" for x in sp_rows))
smk = [x for x in sp_rows if x["cell"] == "smoke"]
check("748 smoke 8 rows all 10000 once", len(smk) == 8 and all(
    x["status"] == "ok" and x["records_present"] == "10000" and x["duplicates"] == "0" for x in smk))
TOOLS = [("vtop", "strong"), ("fluent-bit", "durable"), ("vector", "acks"), ("vector", "disk-buffer")]


def cellrows(tool, cell, rot="rename"):
    return [x for x in sp_rows if (x["system"], x["profile"]) == tool and x["cell"] == cell and x["rotation"] == rot]


def ints(rs, col):
    return [int(x[col]) for x in rs]


for c in ["crash-K1", "crash-K2", "crash-K3"]:
    for t in TOOLS:
        check(f"748 {t} {c} 3 runs", len(cellrows(t, c)) == 3)
        if t != ("vtop", "strong") or c != "crash-K2":
            rs = cellrows(t, c)
            check(f"748 {t} {c} 9 kills", sum(ints(rs, "kills")) == 9 and all(x["status"] == "ok" for x in rs))
            check(f"748 {t} {c} 1600000 expected", all(x["records_expected"] == "1600000" for x in rs))
for rot in ["rename", "copytruncate"]:
    for t in TOOLS:
        k4 = cellrows(t, "crash-K4-rotation", rot)
        check(f"748 {t} K4 {rot} 3 runs x 3 kills", len(k4) == 3 and all(x["kills"] == "3" for x in k4))
        check(f"748 {t} K4 {rot} 130000", all(x["records_expected"] == "130000" for x in k4))
        dw = cellrows(t, "down-while-rotating", rot)
        check(f"748 {t} stopped {rot} 3 runs ok", len(dw) == 3 and all(x["status"] == "ok" for x in dw))
        check(f"748 {t} stopped {rot} 99999", all(x["records_expected"] == "99999" for x in dw))
# VTOP: no gap anywhere; duplicates only in down-while-rotating, 2,031 each
V = ("vtop", "strong")
vrows = [x for x in sp_rows if (x["system"], x["profile"]) == V and x["cell"] != "smoke" and x["status"] == "ok"]
check("748 vtop rows with counts", len(vrows) == 3 + 1 + 3 + 6 + 6, str(len(vrows)))
for col in ["gaps", "torn_objects", "orphan_objects", "unexpected"]:
    check(f"748 vtop {col} 0", all(x[col] == "0" for x in vrows))
check("748 vtop dups 0 under kills", all(x["duplicates"] == "0" for x in vrows if x["cell"].startswith("crash-")))
check("748 vtop dups 2031 when stopped", ints([x for x in vrows if x["cell"] == "down-while-rotating"], "duplicates")
      == [2031] * 6)
vk2 = cellrows(V, "crash-K2")
check("748 vtop K2 two failed", [x["status"] for x in vk2] == ["failed", "failed", "ok"]
      and all("no K2 kill fired" in x["note"] for x in vk2[:2]))
check("748 vtop K2 run 3 one kill", vk2[2]["kills"] == "1" and vk2[2]["kills_planned"] == "3")
check("748 vtop K2 kills.csv one row", len([x for x in sp_kills if (x["system"], x["cell"]) == ("vtop", "crash-K2")]) == 1)
check("748 torn 0 everywhere", all(x["torn_objects"] in ("0", "") for x in sp_rows))
# other tools
FB, VA, VD = ("fluent-bit", "durable"), ("vector", "acks"), ("vector", "disk-buffer")
fbk = [x for c in ["crash-K1", "crash-K2", "crash-K3"] for x in cellrows(FB, c)]
check("748 fluent-bit K1-K3 gaps", sorted(ints(fbk, "gaps")) == sorted([1956, 3749, 4401, 6357, 7498, 4075, 4890, 8313, 3586]))
check("748 fluent-bit K1-K3 gaps sum 44825 / range", sum(ints(fbk, "gaps")) == 44825
      and min(ints(fbk, "gaps")) == 1956 and max(ints(fbk, "gaps")) == 8313)
check("748 fluent-bit K1-K3 max dup", max(ints(fbk, "duplicates")) == 106765)
for t, mx in [(VA, 224592), (VD, 525788)]:
    rs = [x for c in ["crash-K1", "crash-K2", "crash-K3"] for x in cellrows(t, c)]
    check(f"748 {t} K1-K3 gaps 0", sum(ints(rs, "gaps")) == 0)
    check(f"748 {t} K1-K3 max dup", max(ints(rs, "duplicates")) == mx)
TABLE = {  # (cell, rotation) -> tool -> (gaps summed, max duplicates)
    ("crash-K4-rotation", "rename"): {V: (0, 0), FB: (0, 0), VA: (0, 0), VD: (25250, 911)},
    ("crash-K4-rotation", "copytruncate"): {V: (0, 0), FB: (0, 24790), VA: (30000, 10000), VD: (39074, 12356)},
    ("down-while-rotating", "rename"): {V: (0, 2031), FB: (0, 0), VA: (0, 0), VD: (0, 0)},
    ("down-while-rotating", "copytruncate"): {V: (0, 2031), FB: (0, 2031), VA: (6093, 2031), VD: (6093, 2031)},
}
for (c, rot), per in TABLE.items():
    for t, (g, d) in per.items():
        rs = cellrows(t, c, rot)
        check(f"748 table {c} {rot} {t}", (sum(ints(rs, "gaps")), max(ints(rs, "duplicates"))) == (g, d),
              str((sum(ints(rs, "gaps")), max(ints(rs, "duplicates")))))
check("748 fluent-bit no gap in rotation cells", all(x["gaps"] == "0" for x in sp_rows if x["system"] == "fluent-bit"
                                                     and x["cell"] in ("crash-K4-rotation", "down-while-rotating")))
check("748 disk-buffer K4 rename range", sorted(ints(cellrows(VD, "crash-K4-rotation"), "gaps")) == [8319, 8405, 8526])
# evidence: the tap counts the bucket-creation PUT as put_n 1; the duplicated range
tap = rows(SP / "evidence/vtop-strong-crash-K2-1-file-rename.tap.csv")
check("748 tap PUT /bench/ 409 put_n 1", (tap[0]["method"], tap[0]["path"], tap[0]["status"], tap[0]["put_n"])
      == ("PUT", "/bench/", "409", "1"))
check("748 tap no K2 kill in run 1", not any(x["killed"] for x in tap))
tap12 = rows(SP / "evidence/vtop-strong-crash-K1-2-file-rename.tap.csv")
check("748 K1 N=1 kill at bucket PUT", any(x["path"] == "/bench/" and x["put_n"] == "1" and x["killed"] == "K1" for x in tap12))
for rot in ["rename", "copytruncate"]:
    lg = (SP / f"evidence/vtop-strong-down-while-rotating-1-file-{rot}.vtop-log.txt").read_text()
    check(f"748 log {rot} app.log b0-408231", "range b0-408231 of /spool/file/app.log is stored yet" in lg)
    check(f"748 log {rot} app.log.4 re-archived", "range b0-408231 of /spool/file/app.log.4 is stored yet" in lg)
    gs = json.loads((SP / f"evidence/vtop-strong-down-while-rotating-1-file-{rot}.generator-state.json").read_text())
    check(f"748 generator {rot} 99999", gs["next_seq"] == 99999)
check("748 2031 lines = 408231 bytes / 201", 408231 // 201 == 2031 and 408231 % 201 == 0)

# ---------------------------------------------------------------- the text
LITERALS = [
    "c6i.4xlarge", "100{,}000", "Kafka~4.3.2", "Vector~0.61.0", "12.1.2", "51{,}621",
    "34{,}705--34{,}712", "41{,}801--44{,}841", "934", "1{,}638.7", "2{,}618.7", "1{,}084.0", "34 of 48",
    "318.9", "306.1", "4.0\\%", "2.1", "142--144", "8--12\\%", "\\#932", "2.40.3", "1.76.0", "2.3.0",
    "100\\,ms", "10\\,Mbit/s", "48 of 48",
    # #748 (H4.5)
    "Fluent Bit~5.2.0", "1{,}600{,}000", "130{,}000", "99{,}999", "2{,}031", "1{,}956--8{,}313", "500\\,ms",
    "10{,}000 more lines", "44{,}825", "106{,}765", "224{,}592", "525{,}788", "25{,}250", "911", "30{,}000",
    "39{,}074", "24{,}790", "12{,}356", "6{,}093", "tab:s_c6i_spool",
]
for p in SUPPS:
    if not p.exists():
        check(f"exists {p}", False)
        continue
    t = p.read_text()
    sec = t.split("\\section{Archive, File, and Link Benchmarks on One EC2 Host}")
    check(f"section present {p.relative_to(ROOT)}", len(sec) == 2)
    if len(sec) != 2:
        continue
    body = sec[1]
    for lit in LITERALS:
        check(f"literal {lit!r} in {p.relative_to(ROOT)}", lit in body)
    check(f"no exactly-once claim {p.relative_to(ROOT)}", "at-least-once" in body)
for p in MAINS:
    t = p.read_text()
    if "archive benchmark" in t:
        i = t.index("archive benchmark")
        s = t[i - 200:i + 600]
        for lit in ["c6i.4xlarge", "934"]:
            check(f"main literal {lit!r} in {p.relative_to(ROOT)}", lit in s)

for p in MAINS:
    t = p.read_text()
    check(f"main: rotation caveat {p.relative_to(ROOT)}", "rotating or truncating a file except on one host;" in t
          and "file rotation or truncation during a run;\n" not in t)

print(f"{passes} checks pass, {failures} fail")
sys.exit(1 if failures else 0)
