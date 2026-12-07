#!/usr/bin/env python3
"""Diagnostic for the v0.11.0 RQ3 uncompressed-SHA-256 result (REPIN-v0110-STATUS, "finding to check").

Runs the continuous engine (exp_cost.one_run_mode, same steady-state rule) on one dataset for a few
variants that separate the cost of hashing from the cost of not compressing, and the effect of the
upload width. One build per process (VTOP_BUILD is read at import); the driver shell alternates builds
rep by rep so both see the same host conditions.

  sha256-nocomp      the RQ3 variant (sha256, compression none, width 8)
  size-only          the RQ3 baseline (checksum none, zstd, width 8)
  none-nocomp        checksum none, compression none, width 8: the uncompressed path without hashing
  sha256-nocomp-w1   sha256-nocomp at width 1
  none-nocomp-w1     none-nocomp at width 1

Output: one JSON line per run appended to --out (same fields as runs.jsonl plus build and variant).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from exp_cost import one_run_mode  # noqa: E402
from vtoplab import VTOP_BUILD, VTOP_COMMIT, Variant  # noqa: E402

VARIANTS = {
    "sha256-nocomp": Variant("sha256-nocomp", compression="none"),
    "size-only": Variant("size-only", checksum="none", strong=False),
    "none-nocomp": Variant("none-nocomp", checksum="none", strong=False, compression="none"),
    "sha256-nocomp-w1": Variant("sha256-nocomp-w1", compression="none", concurrency=1),
    "none-nocomp-w1": Variant("none-nocomp-w1", checksum="none", strong=False, compression="none", concurrency=1),
    "sha256-w1": Variant("sha256-w1", concurrency=1),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="bgl")
    ap.add_argument("--variants", default=",".join(VARIANTS))
    ap.add_argument("--rep", type=int, required=True)
    ap.add_argument("--work", type=Path, required=True, help="scratch directory for raw run folders")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    for vn in a.variants.split(","):
        rec = one_run_mode(a.work / VTOP_BUILD, a.dataset, vn, VARIANTS[vn], a.rep)
        rec.update(build=VTOP_BUILD, vtop_commit=VTOP_COMMIT, concurrency=VARIANTS[vn].concurrency)
        with open(a.out, "a") as fh:
            fh.write(json.dumps(rec) + "\n")
        print(f"{VTOP_BUILD} {vn:18s} r{a.rep} {rec['mib_per_s']:7.1f} MiB/s cpu={rec['cpu_s']:.2f}s "
              f"rss={rec['max_rss_mib']}MiB drained={rec['drained']}", flush=True)


if __name__ == "__main__":
    main()
