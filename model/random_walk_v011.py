#!/usr/bin/env python3
"""Random schedules of the pipelined model (vtop_model_v011.py) beyond its exhaustive bound (W <= 3).

Not a proof and not exhaustive: it samples executions with more batches of the unit in flight and more faults than
the breadth-first check can cover, and checks the same properties (I1, I2 in adapter_commit; every range archived in
a terminal state). The control rows drop one rule each and must violate, or the sampling has no power.
"""
import json, multiprocessing as mp, random, sys
import vtop_model_v011 as m


def walk(p, rng, steps):
    s = m.State(up=True, H=0, C=0, ledger=(), storage=())
    widest = 0
    for i in range(steps):
        try:
            nxt = list(m.successors(s, p))
        except m.Violation as v:
            return v.prop, i, widest
        if not nxt:
            break
        # Reads and row writes get extra weight, so that the queue fills; crashes and failures stay bounded by p.
        w = [6 if l.startswith(("read_seal", "record(")) else 0.15 if l.startswith("crash") else 1 for l, _ in nxt]
        s = m.normalize(rng.choices(nxt, w)[0][1], p)
        widest = max(widest, len(s.queue))
    if s.up and s.C >= p.ranges and not all(m.ever_verified(s, r) for r in range(p.ranges)):
        return "I5", steps, widest
    return ("done" if s.C >= p.ranges else "cut"), steps, widest


def job(a):
    kw, seed, count = a
    p, rng = m.Params(**kw), random.Random(seed)
    out = {"walks": 0, "done": 0, "cut": 0, "violations": {}, "widest": 0}
    for _ in range(count):
        r, _, w = walk(p, rng, 600)
        out["walks"] += 1
        out["widest"] = max(out["widest"], w)
        if r in ("done", "cut"):
            out[r] += 1
        else:
            out["violations"][r] = out["violations"].get(r, 0) + 1
    return out


BASE = dict(variant="v011", rows="seal", ranges=8, width=4, fails=4, crashes=3, ledger_loss=2, mutations=2,
            insert_fails=1, insert_fix=True)
ROWS = [("protocol W=4", {}), ("protocol W=6", dict(width=6, ranges=10)), ("protocol W=8", dict(width=8, ranges=12, fails=6)),
        ("control: rows by task W=6", dict(rows="task", width=6, ranges=10)),
        ("control: no hold W=6", dict(variant="v011-nosupersede", width=6, ranges=10)),
        ("control: no hand-back W=6", dict(variant="v011-nohandback", width=6, ranges=10)),
        ("control: any-order commit W=6", dict(variant="v011-noorder", width=6, ranges=10))]

if __name__ == "__main__":
    # 20,000 walks per protocol row and 4,000 per control, in 8 fixed seeds: the counts repeat exactly.
    procs, res = 8, []
    with mp.Pool(procs) as pool:
        for name, d in ROWS:
            b = 2500 if name.startswith("protocol") else 500
            parts = pool.map(job, [({**BASE, **d}, 1000 * k + 7, b) for k in range(procs)])
            t = {k: sum(x[k] for x in parts) for k in ("walks", "done", "cut")}
            t["widest"] = max(x["widest"] for x in parts)
            t["violations"] = {k: sum(x["violations"].get(k, 0) for x in parts) for k in ("I1", "I2", "I5")}
            res.append({"row": name, **{**BASE, **d}, **t})
            print(f"{name:32s} walks {t['walks']:8d} finished {t['done']:8d} cut {t['cut']:6d} widest {t['widest']} violations {t['violations']}", flush=True)
    if len(sys.argv) > 1:
        json.dump(res, open(sys.argv[1], "w"), indent=1)
