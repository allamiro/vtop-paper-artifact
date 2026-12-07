#!/usr/bin/env python3
"""Ledger-contiguity check for E-RQ1-F (REPIN-v0110.md, section F1.4).

The pipelined engine (vtop-engine #892, fix #924) is safe after a crash only
if, for every source unit u, the durable ledger rows of u cover a contiguous
run of byte ranges from the committed point C(u) up to the highest recorded
end. A hole above C(u) is the precondition of the 08e072a0 data loss: recovery
rewinds to the lowest uncommitted row start, and a row starting above C(u)
moves the file adapter forward past bytes that no row records. A hole below
C(u) means that already happened (committed rows on both sides of a gap).

The check reads ledgers only. It does not change exp_crash.py or the trial
record format (trials.jsonl):

  run    runs exp_crash.py unchanged, except that a copy of the ledger
         (vtop.db and its WAL) is saved before every oracle call, that is after
         each kill (and power cut) and after the final drain, under
         <trial>/raw/ledger-snapshots/NN/. Arguments after ``run`` go to
         exp_crash.py.
  check  checks every snapshot (or, for a trial without snapshots, the final
         raw/state/vtop.db) under the given run directories, and prints one
         line per trial. ``--json`` writes the per-snapshot detail.

Each ledger is opened from a temporary copy, so the evidence is not touched.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path

CODE = Path(__file__).resolve().parent


def _unit(p: dict) -> str:
    return p.get("path") or p.get("spool_path") or p.get("spool_id")


def check_ledger(db: Path) -> dict:
    """Return per-unit committed point, recorded end, and holes in [0, max end)."""
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "vtop.db"
        shutil.copy2(db, tmp)
        wal = Path(str(db) + "-wal")
        if wal.exists():
            shutil.copy2(wal, Path(str(tmp) + "-wal"))
        con = sqlite3.connect(tmp)
        try:
            rows = con.execute("SELECT batch_id, state, progress_start_json, progress_end_json FROM batches").fetchall()
        finally:
            con.close()
    units: dict[str, list[tuple[int, int, str, str]]] = {}
    for bid, state, ps, pe in rows:
        s, e = json.loads(ps), json.loads(pe)
        if "start_byte" not in e:  # not a byte-range source (Kafka): out of scope here
            continue
        start = min(int(s.get("start_byte", e["start_byte"])), int(e["start_byte"]))
        units.setdefault(_unit(e), []).append((start, int(e["end_byte"]), state, bid))
    out = {}
    for u, iv in sorted(units.items()):
        iv.sort()
        c = max((e for _, e, st, _ in iv if st == "source_committed"), default=0)
        max_end = max(e for _, e, _, _ in iv)
        holes, reach, below = [], 0, None
        for s, e, st, bid in iv:
            if s > reach:
                holes.append({"from": reach, "to": s, "below_committed": s <= c,
                              "row_below": below, "row_above": {"state": st, "start": s, "end": e}})
            if e > reach:
                reach, below = e, {"state": st, "start": s, "end": e}
        out[Path(u).name] = {"committed": c, "max_end": max_end, "rows": len(iv),
                             "rows_above_committed": sum(1 for _, e, _, _ in iv if e > c),
                             "holes_above_committed": sum(1 for h in holes if not h["below_committed"]),
                             "holes_below_committed": sum(1 for h in holes if h["below_committed"]),
                             "holes": holes}
    return out


def _snapshots(trial_dir: Path) -> list[tuple[str, Path]]:
    snap = trial_dir / "raw" / "ledger-snapshots"
    if snap.is_dir():
        return [(d.name, d / "vtop.db") for d in sorted(snap.iterdir()) if (d / "vtop.db").exists()]
    final = trial_dir / "raw" / "state" / "vtop.db"
    return [("final-only", final)] if final.exists() else []


def cmd_check(a) -> int:
    detail, bad = [], 0
    for run_dir in map(Path, a.runs):
        kills = {}
        tj = run_dir / "trials.jsonl"
        if tj.exists():
            for line in tj.read_text().splitlines():
                r = json.loads(line)
                kills[f"{r['scenario']}-t{r['trial']:02d}"] = r["kills"]
        for trial_dir in sorted((run_dir / "raw").glob("*-t[0-9][0-9]")):
            snaps = _snapshots(trial_dir)
            k = kills.get(trial_dir.name)
            above = below = 0
            for label, db in snaps:
                when = ("final" if label.isdigit() and k is not None and int(label) >= k else
                        f"kill{int(label)}" if label.isdigit() else label)
                res = check_ledger(db)
                ha = sum(v["holes_above_committed"] for v in res.values())
                hb = sum(v["holes_below_committed"] for v in res.values())
                above, below = above + ha, below + hb
                detail.append({"run": str(run_dir), "trial": trial_dir.name, "snapshot": label, "when": when,
                               "holes_above_committed": ha, "holes_below_committed": hb, "units": res})
                if ha or hb:
                    for name, v in res.items():
                        for h in v["holes"]:
                            print(f"  HOLE {trial_dir.name} {when} {name} [{h['from']}, {h['to']}) "
                                  f"{'below' if h['below_committed'] else 'above'} C={v['committed']} "
                                  f"above-row={h['row_above']['state']}")
            bad += bool(above or below)
            print(f"{trial_dir.name:16s} snapshots={len(snaps)} holes_above_C={above} holes_below_C={below}", flush=True)
    if a.json:
        Path(a.json).write_text(json.dumps(detail, indent=1))
    return 1 if bad else 0


def cmd_run(argv: list[str]) -> int:
    sys.path.insert(0, str(CODE))
    import exp_crash  # noqa: E402

    real_oracle = exp_crash.oracle

    def oracle_with_snapshot(run):
        snap = run.raw / "ledger-snapshots"
        d = snap / f"{len(list(snap.glob('[0-9][0-9]'))) if snap.exists() else 0:02d}"
        d.mkdir(parents=True, exist_ok=True)
        for suffix in ("", "-wal"):
            f = Path(str(run.db) + suffix)
            if f.exists():
                shutil.copy2(f, d / f.name)
        return real_oracle(run)

    exp_crash.oracle = oracle_with_snapshot
    sys.argv = ["exp_crash.py", *argv]
    exp_crash.main()
    return 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "run":
        raise SystemExit(cmd_run(sys.argv[2:]))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("runs", nargs="+", help="exp_crash.py output directories (with raw/<scenario>-tNN)")
    c.add_argument("--json", help="write per-snapshot detail here")
    sub.add_parser("run", help="exp_crash.py with ledger snapshots; pass exp_crash.py arguments after 'run'")
    raise SystemExit(cmd_check(ap.parse_args()))


if __name__ == "__main__":
    main()
