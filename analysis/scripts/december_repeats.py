"""Check extracted December workflow result directories and print counts in repetition order.

Pass exact run directories, not artifact roots (they include unrelated archived results).
The file and Kafka plans use different inputs. Neither replaces the v0.11.1 EC2 evidence.
"""
import csv
import gzip
import hashlib
import re
import json
from collections import Counter, defaultdict
from pathlib import Path
import sys

BEFORE = "8d59fa63a99c89080d000783a204f8916f1f6b8d"
AFTER = "2193931193322f2ae0894a6d9164b71361b15498"
KAFKA = "e7890a30499f028a04a2d87f2948d9da44ad4011"
PLANS = {
    "hosted-crash": [(f"crash-K{i}", "rename", 1600000) for i in range(1, 4)],
    "hosted-rotation": [(c, r, n) for c, n in (("crash-K4-rotation", 130000),
                                                ("down-while-rotating", 99999))
                        for r in ("rename", "copytruncate")],
    "hosted-disk-buffer": [("crash-K2", "1024", 100000)],
}
EC2 = Path(__file__).resolve().parents[2] / "experiments/rq5-cloud/bench-c6i-v0111"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def recount(log, tag, n, gaps, dup):
    """Count sequence IDs directly in the downloaded store snapshot, without the harness."""
    snapshots = list(log.glob("snap-*/objects"))
    check(len(snapshots) == 1, f"expected one store snapshot in {log}")
    state = log / "generator-state.json"
    if state.exists():
        check(json.loads(state.read_text())["next_seq"] == n, f"generator count in {log}")
    seen, total = bytearray(n), 0
    token = re.compile(rb"vtb-" + tag + rb"-(\d{10})")
    for path in snapshots[0].rglob("*"):
        if not path.is_file() or path.name.endswith(".manifest.json"):
            continue
        with gzip.open(path, "rb") as stream:
            body = stream.read()
        ids = token.findall(body)
        check(len(ids) == body.count(b"\n") + int(bool(body) and not body.endswith(b"\n")),
              f"unexpected line or tag in {path}")
        for seq in ids:
            seen[int(seq)] = 1
        total += len(ids)
    absent = seen.count(0)
    check((absent, total - n + absent) == (gaps, dup), f"snapshot disagrees in {log}")
    return seen


def check_kafka_logs(log, profile, seen):
    missing = log / "missing.json"
    ids = json.loads(missing.read_text())["missing"] if missing.exists() else []
    check(ids == [i for i, present in enumerate(seen) if not present], f"missing IDs disagree in {log}")
    if profile == "disk-buffer":
        snapshots = json.loads((log / "buffer.json").read_text())
        check([s["kill"] for s in snapshots] == [1, 2, 3], f"snapshot count in {log}")
        for s in snapshots:
            if s["beyond"] is not None:
                check(s["beyond"] == max(0, s["ledger"]["reader_last_record"] - s["lines"]),
                      f"ledger arithmetic in {log}")
        return "/".join("?" if s["beyond"] is None else str(s["beyond"]) for s in snapshots)


def report(folder):
    env = json.loads((folder / "environment.json").read_text())
    plan, rev = env["plan"]["name"], env["harness_commit"]
    kafka = plan == "hosted-disk-buffer"
    kind = "archive" if kafka else "spool"
    check(plan in PLANS and rev in ((KAFKA,) if kafka else (BEFORE, AFTER)), "unexpected plan/build")
    check(env["run_state"] == "complete" and env["run_id"] == folder.name
          and folder.name.startswith(f"{kind}-{plan}-"), "wrong or incomplete run")
    engine = env["comparable"]["vtop_commit"]
    profiles = {("vector", "acks"): "0.61.0", ("vector", "disk-buffer"): "0.61.0"}
    if not kafka:
        check(env["comparable"]["vtop_engine_tree"] == "28778833771d", "engine tree changed")
        profiles.update({("fluent-bit", "durable"): "5.2.0", ("vtop", "strong"): engine[:12]})
    ref = EC2 / ("746-store-kills" if kafka else f"748/spool-{plan}-v0111")
    original = json.loads((ref / "environment.json").read_text())["configs"]
    rows, kills = read_csv(folder / f"{kind}.csv"), read_csv(folder / "kills.csv")
    expected = {}
    for system, profile in profiles:
        cfg = env["configs"][system][profile]
        check(hashlib.sha256(cfg["text"].encode()).hexdigest() == cfg["sha256"], "config digest")
        if rev != AFTER and system != "vtop":
            check(cfg["sha256"] == original[system][profile]["sha256"], "EC2 tool config changed")
        expected[system, profile, "smoke", "1024" if kafka else "rename", "1"] = 10000
        for cell, variant, n in PLANS[plan]:
            for rep in range(1, 11 if kafka else 4):
                expected[system, profile, cell, variant, str(rep)] = n
    # kills.csv omits the rotation style. Check the combined multiplicities for K4,
    # and each style's own fired count in spool.csv.
    fired, groups, ledgers = Counter(), defaultdict(dict), {}
    tag = hashlib.sha256(folder.name.encode()).hexdigest()[:8].encode()
    for r in rows:
        system, profile, cell, rep = (r[k] for k in ("system", "profile", "cell", "repetition"))
        variant = r["record_size" if kafka else "rotation"]
        key = system, profile, cell, variant, rep
        check(key in expected, f"duplicate or unexpected row {key}")
        n = expected.pop(key)
        check(r["run_id"] == folder.name and r["host_class"] == "hosted"
              and r["vtop_commit"] == engine and r.get("source", "file") == "file"
              and r["config_sha256"] == env["configs"][system][profile]["sha256"]
              and r["system_version"] == profiles[system, profile], f"metadata {key}")
        check(r["status"] == "ok", f"{key} {r['status']} {r['note']}")
        gaps, dup = int(r["gaps"]), int(r["duplicates"])
        check(n == int(r["records_expected"]) == int(r["records_present"]) + gaps
              and min(gaps, dup) >= 0 and gaps <= n, f"counts {key}")
        check(all(r[k] == "0" for k in ("torn_objects", "orphan_objects", "unexpected")),
              f"inspect object anomalies {key}")
        suffix = variant if kafka else "file-" + variant
        log = folder / "logs" / f"{system}-{profile}-{cell}-{rep}-{suffix}"
        seen = recount(log, tag, n, gaps, dup)
        if cell == "smoke":
            check(gaps == dup == 0, f"smoke {key}")
            continue
        if cell.startswith("crash-"):
            check(r["kills"] == r.get("kills_planned", "3") == "3", f"partial kills {key}")
            for i in range(3):
                fired[folder.name, system, profile, cell, rep, str(i), cell.split("-")[1]] += 1
        if kafka:
            ledgers[int(rep), profile] = check_kafka_logs(log, profile, seen)
        groups[cell, variant, profile][int(rep)] = (gaps, dup)
    check(not expected, f"absent rows {list(expected)}")
    check(all(r["kind"] == r["trigger"] and (not kafka or r["n"] == "1") for r in kills),
          "kill trigger differs from plan")
    observed = Counter(tuple(r[k] for k in ("run_id", "system", "profile", "cell", "repetition",
                                            "index", "kind")) for r in kills)
    check(observed == fired, "kill log differs from measurements")
    print(f"\n{folder.name} {rev[:8]} ({len(rows)} rows including smoke, {len(kills)} kills)")
    print("cell / variant / profile | gaps | duplicates")
    for key, counts in sorted(groups.items()):
        cols = zip(*(counts[i] for i in sorted(counts)))
        print(" ".join(key), *("/".join(map(str, col)) for col in cols), sep=" | ")
    if kafka:
        print("Ledger ahead of stored lines by kill (? = unknown)")
        for (rep, profile), values in sorted(ledgers.items()):
            if values:
                print(rep, values)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Pass one or more extracted run directories.")
    for arg in sys.argv[1:]:
        report(Path(arg))
