#!/usr/bin/env python3
"""Audit of E-RQ1-F power-loss cuts against SQLite's checkpoint (AUDIT-20261122-power-loss-checkpoint.md).

Before the C46 fix, vtoplab.power_loss_truncate cut the WAL at the last fsynced (VERIFIED/SOURCE_COMMITTED)
commit without looking at how far SQLite had already checkpointed the WAL into vtop.db. A cut below the
checkpointed frames rebuilds an old WAL prefix on top of a newer main file: a mixed image that no power loss can
produce (sometimes "malformed", sometimes readable with rows from after the cut).

Runs made before the fix kept only the per-kill record in trials.jsonl ({wal_bytes, kept_bytes, commits,
dropped_commits}); the WAL index (-shm) of each kill is gone. Each such cut is classified from facts that hold for
every v0.10.x build (sqlx SQLite pool, no explicit checkpoint, SQLite's default wal_autocheckpoint = 1000 pages,
4 KiB pages, no other checkpoint while the engine runs):

  not-affected:no-commit-dropped   dropped_commits == 0: no committed frame was removed, so no mix is possible.
  not-affected:wal-below-autockpt  the WAL file never reached 1000 frames since it was created or last truncated,
                                   so no auto-checkpoint ran on it (nBackfill = 0 for every frame in it).
  possible                         the WAL file reached >= 1000 frames and commits were dropped. A checkpoint ran in
                                   that life; whether it reached past the cut depends on whether the WAL had
                                   restarted after it. ``est_gen_frames`` estimates the current generation's length
                                   (kept frames + dropped commits x mean frames per kept commit): below 1000 the WAL
                                   restarted after the checkpoint and the cut lies in a fresh, uncheckpointed
                                   generation.

Runs made with the fix also write <trial>/raw/power-cuts.jsonl (checkpoint position and chosen cut per kill);
for those the audit also reports how often the fix raised the cut to the checkpoint.

  research/.venv/bin/python -I research/experiments/rq1-source-safety/code/power_cut_audit.py <result dir> ... [--json F]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

PAGE = 4096
FRAME = 24 + PAGE
HDR = 32
AUTOCKPT = 1000  # SQLite's default wal_autocheckpoint (pages = frames)


def frames(nbytes: int) -> float:
    return max(0.0, (nbytes - HDR) / FRAME)


def classify(cut: dict) -> dict:
    wf, kf = frames(cut["wal_bytes"]), frames(cut["kept_bytes"])
    out = {"wal_frames": round(wf, 1), "kept_frames": round(kf, 1), "commits": cut["commits"],
           "dropped_commits": cut["dropped_commits"], # cuts sit on commit boundaries (the WAL file itself may end in a torn frame)
           "page_size_consistent": cut["kept_bytes"] <= HDR or (cut["kept_bytes"] - HDR) % FRAME == 0}
    if cut["dropped_commits"] == 0:
        out["class"] = "not-affected:no-commit-dropped"
    elif wf < AUTOCKPT:
        out["class"] = "not-affected:wal-below-autockpt"
    else:
        kept_commits = cut["commits"] - cut["dropped_commits"]
        per = kf / kept_commits if kept_commits > 0 else None
        out["class"] = "possible"
        out["est_gen_frames"] = round(kf + cut["dropped_commits"] * per, 1) if per else None
        out["frames_needed_per_dropped_commit"] = round((AUTOCKPT - kf) / cut["dropped_commits"], 1)
        out["mean_frames_per_kept_commit"] = round(per, 2) if per else None
    return out


def audit(d: Path) -> dict:
    rows, notes = [], []
    for line in (d / "trials.jsonl").read_text().splitlines():
        r = json.loads(line)
        if r["scenario"] != "power-loss":
            continue
        for k, e in enumerate(r["events"]):
            if e.get("power_cut") is None:
                rows.append({"trial": r["trial"], "kill": k, "class": "wal-deleted" if e.get("wal_deleted") else "none"})
                continue
            rows.append({"trial": r["trial"], "kill": k, "complete": r["complete"],
                         "unsafe": [r["unsafe_commits_at_crash"], r["unsafe_commits_final"]], **classify(e["power_cut"])})
        nf = d / "raw" / f"power-loss-t{r['trial']:02d}" / "raw" / "power-cuts.jsonl"
        if nf.exists():
            notes += [dict(json.loads(x), trial=r["trial"]) for x in nf.read_text().splitlines()]
    counts: dict[str, int] = {}
    for x in rows:
        counts[x["class"]] = counts.get(x["class"], 0) + 1
    res = {"dir": str(d), "power_cuts": len(rows), "counts": counts,
           "possible": [x for x in rows if x["class"] == "possible"],
           "page_size_consistent": all(x.get("page_size_consistent", True) for x in rows)}
    if notes:
        res["notes"] = {
            "cuts": len(notes),
            "checkpoint_found": sum(1 for n in notes if (n.get("floor_frame") or 0) > 0),
            "raised_to_checkpoint": sum(1 for n in notes if n.get("cut_raised_to_floor")),
            "no_cut": sum(1 for n in notes if str(n.get("decision", "")).startswith("no-cut")),
            "image_fallback": sum(1 for n in notes if "image-fallback" in str(n.get("decision", ""))),
            "image_not_ok": sum(1 for n in notes if n.get("image") not in (None, "ok")),
            "decisions": sorted({n.get("decision") for n in notes}),
            # checks of the record-only rule against the WAL index: a checkpoint inside the current WAL needs >= 1000
            # frames in the file; how often the WAL had reached 1000 frames, and how often a checkpoint then lay in it
            "checkpoint_with_wal_below_autockpt": sum(1 for n in notes if (n.get("floor_frame") or 0) > 0
                                                       and frames(n["wal_bytes"]) < AUTOCKPT),
            "wal_reached_autockpt": sum(1 for n in notes if frames(n["wal_bytes"]) >= AUTOCKPT),
            "wal_reached_autockpt_and_checkpoint_in_gen": sum(1 for n in notes if frames(n["wal_bytes"]) >= AUTOCKPT
                                                               and (n.get("floor_frame") or 0) > 0),
        }
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dirs", nargs="+", type=Path)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    out = [audit(d) for d in a.dirs]
    for r in out:
        print(f"{r['dir']}: {r['power_cuts']} power cuts; {r['counts']}; page size 4 KiB consistent: "
              f"{r['page_size_consistent']}")
        for x in r["possible"]:
            print(f"  possible t{x['trial']:02d} kill {x['kill']}: WAL {x['wal_frames']} frames, cut at "
                  f"{x['kept_frames']} frames, {x['dropped_commits']} of {x['commits']} commits dropped, est. generation "
                  f"{x['est_gen_frames']} frames (needs {x['frames_needed_per_dropped_commit']} frames per dropped commit "
                  f"to reach {AUTOCKPT}; kept commits average {x['mean_frames_per_kept_commit']}); trial complete "
                  f"{x['complete']}, unsafe {x['unsafe']}")
        if "notes" in r:
            print(f"  notes: {r['notes']}")
    if a.json:
        a.json.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
