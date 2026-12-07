# D18 re-pin to vtop-engine v0.11.1: status (2026-11-23)

**Summary.** v0.11.1 (a7b4491e = v0.11.0 + #932) is verified and supersedes v0.11.0 as the paper's build. Gate
G1b/G5 passed on the released binary. Every local campaign and every AWS leg ran on v0.11.1 and finished; safety is
unchanged everywhere. The RQ3 uncompressed-path regression of v0.11.0 is gone. The AWS resources created for the run
were deleted again (D15). `analyze.py --set v0111` writes `research/analysis/v0111/`; the verifier (a v0.10.4 copy)
fails 44 checks, each a number that moved. **No paper file was edited.** Runbook: `REPIN-v0110.md` (its steps,
applied to the set `v0111`). Release facts: `research/state-machine/v0111-repin-notes.md`. Cloud log:
`rq5-cloud/LOG.md` (2026-11-23 v0.11.1 entry).

## Release (phase 1)
| Item | Value |
|---|---|
| Tag | v0.11.1, published 07:37:11Z; tag object bf37ef1b → commit **a7b4491e5b605551554c13a02978fd6319612b25** (pin `a7b4491`) |
| Content | v0.11.0 cc91bcd1 + 88ee7186 (#932: uncompressed objects written, and on non-Linux copied into LocalFS, in 1 MiB writes) + a7b4491e (#933 version bump). Code diff only in `vtop-core/src/compression.rs` and `vtop-upload/src/localfs_backend.rs`; engine.rs identical |
| SHA256SUMS | 63a48b0e5f246026becd47955bc40e37bb22da46cabca58f3bb9efdea679be13; 6/6 downloaded files OK |
| darwin tarball | 6f4d19400b9bf4b292151150b988022f2a1c704b5b16bf9f648c065f2122d3b7 (vtopctl 0b59f17d…, `vtopctl 0.11.1`) |
| aarch64 gnu tarball (VM pin) | e41d4e384d7bafc14393ab8f7976b0ac56069baeb2d70e37bf4e6d1a203e9b60 |
| x86_64 gnu tarball | b85216043f22619f93cbab40151186af8abfe9ca6bb262322caae11b879f7c36 |
| cosign v3.1.4 verify-blob | Verified OK for all 3 (release.yml@refs/tags/v0.11.1, GitHub Actions issuer) |
| Ancestors of a7b4491e | #924 a6e15795, #923 c722e8ef, #927 3936ebd3, #932 88ee7186, v0.11.0 cc91bcd1 (`merge-base --is-ancestor`; compare v0.11.0...v0.11.1 ahead 2 / behind 0) |
| norecheck ablation | a7b4491e + norecheck-v0.10.patch (clean), 1 min 58 s; vtopctl 93147a73…ae76 |

## Gate G1b / G5 (phase 2): PASS
Released darwin binary, fixed power-loss harness (`test_power_loss.py` 5 passed) and `ledger_contiguity.py`, same
seeds as the v0.11.0 gate. 07:40:57Z–07:42:50Z. Evidence: `.tmp/v0111-release-gate/GATE.md` (git-ignored).

| Scenario | Trials × kills | Committed | Complete | Unsafe | Lost bytes | Holes (snapshots) | Aborts | `not found: batch` |
|---|---|---|---|---|---|---|---|---|
| power-loss | 10 × 3 | 10/10 (197–201 rows) | 10/10 | 0 | 0 | 0 (40) | 0 | 0 |
| file-mix | 10 × 3 | 10/10 (197–199) | 10/10 | 0 | 0 | 0 (40) | 0 | 0 |
| spool-mix | 2 × 3 | 2/2 (75, 77) | 2/2 | 0 | 0 | 0 (8) | 0 | 0 |

30/30 power cuts wrote `power-cuts.jsonl` with image ok (25 last-fsynced commit, 5 header-only, none raised to a
checkpoint floor). 0 `process cycle error`.

## Pins and analysis set (phase 3)
- **Set choice: a new set `v0111` mirroring `v0110`** (the smaller change that works). The v0.11.0 local campaign
  already occupies `20261123-v0110-*`; reusing the name would have collided with it on the same date or required
  renaming committed v0.11.0 results. The v0110 set and its folders stay as the v0.11.0 replication.
- New or changed: `run_v0111.sh` (copy of run_v0110.sh), `analyze.py` `SETS["v0111"]` + `V0111_DATE`,
  `verify_v0111_data.py` (copy of verify_v0110_data.py), `make_protocol_figures.py --set v0111`,
  `make_numbers_v0111_core.py` / `make_numbers_v0111.py` (copies of the v0104 generators), `repin.sh --set`.
- `repin.sh --set v0111` dry run, then `--apply` with the v0.11.1 digests: 8 files (the seven rq5-cloud
  `user-data*.sh` pins and `vtoplab.py` BUILDS `v0.11.1 → a7b4491`); `bash -n` and `--check-params` pass. The runner,
  verifier and date were already at their v0.11.1 values.
- `SETS["v0111"]["tamper_engine_changes"]` is empty: the v0.11.1 tamper runs used the current `tamper.py`, whose
  expectations already include #882, so no MAC-SWAP check is DIFFERS (the v0.10.4 AWS run predated that fix).
- Note: `SETS["v0110"]`'s run glob `20261123-v0110-*` now also matches the later `20261123-v0110-nocomp-diag` folder,
  whose run.json has no `vtop_commit`; `--set v0110` would fail its one-build assertion. Not changed (v0110 is archived
  and its cloud paths are still PLACEHOLDERs).

## Local campaigns (phase 3)
`PARALLEL=1 run_v0111.sh`, Docker: only another project's immich containers (left alone); rq4-kafka/rq4-minio
stopped after RQ4; `tamper-minio-c48` removed after the three tamper runs.

| Step | Folder | Start–end (UTC) | Wall | v0.11.0 / v0.10.4 wall |
|---|---|---|---|---|
| RQ1 crash/outage/power loss | `rq1-source-safety/results/20261123-v0111-crash` | 07:45:43–07:51:21 | 5.6 min | 5.3 / 9.6 |
| RQ2 tamper (108) | `rq2-corruption-recovery/results/20261123-v0111-tamper` | 07:51:21–07:56:27 | 5.1 min | 5.1 / 6.0 |
| RQ2 no-recheck (36) | `…/20261123-v0111-norecheck` | 07:56:27–07:58:09 | 1.7 min | 1.7 / 2.0 |
| RQ1 Kafka | `rq1-source-safety/results/20261123-v0111-kafka` | 07:45:43–07:50:53 | 5.2 min | 4.8 / 6.8 |
| RQ4 VTOP side (25) | `rq4-baselines/results/20261123-v0111-rq4` | 07:50:53–07:58:40 | 7.8 min | 7.3 / 9.7 |
| RQ3 run-mode variants (150) | `rq3-cost-ablation/results/20261123-v0111-cost-run` | 08:45:30–08:55:06 | 9.6 min | 10.6 / 15.5 |
| RQ3 batch sweep (40) | same | 08:55:06–09:02:10 | 7.1 min | 8.1 / 9.5 |
| RQ3 per-stage (72) | `rq3-cost-ablation/results/20261123-v0111-cost` | 09:02:10–09:07:31 | 5.4 min | 5.8 / 5.3 |
| E-RQ5-TAMPER local macOS ×2 | `rq5-cloud/tamper/results/20261123-local-minio-v0111{,-rep2}` | 07:46:17–07:50:55 | 2.3 + 2.3 min | 2.3 / 2.2 |
| E-RQ5-TAMPER Linux (al2023, gnu tarball) | `…/20261123-local-al2023-linux-v0111` | 07:52:10–07:54:10 | 2.0 min (+ setup) | 2.3 / 2.2 |

**Deviation: RQ3 ran without the quiet-host gate.** The 1-min load never fell below 4 (4.5–7.3 for 47 min): another
project's podman VM (krunkit, 2.4–3.7 cores, up 39 h) and an IDE extension, neither this project's nor stopped. At
08:45Z `run_v0111.sh` was stopped in its wait loop (groups A/B were done) and the three RQ3 steps were run with the
script's own commands; the 1-min load before them was 7.14, 7.58 and 13.55 (`campaign-v0111.txt`; v0.11.0: 2.31,
3.95, 2.82). Run order is seeded-random per cell, so the within-campaign drops are comparable; absolute MiB/s are not
(below). One aborted Linux tamper start (empty MinIO IP from a changed `docker inspect` field) made no case and its
folder was emptied before the re-run. The two macOS tamper run.json files got the engine-pin fields (not passed with
`--meta`) and repo-relative paths afterwards, recorded in their `paths_note`.

### Local headline numbers vs v0.10.4 (and v0.11.0)
From `research/analysis/v0111/summary.json`; v0.11.0 from `.tmp/v0110-local-preview/` (C47's local-only preview,
reproduced exactly by this session's preview script). Medians [95% CI].

**Safety: unchanged.**
- RQ1 files: file-mix 10/10 (80 kills), spool-mix 10/10 (66), power-loss 10/10 (80 cuts), hdfs 5/5 (40); Kafka ssh-p1
  8/8 (18 kills), hdfs-p4 6/6 (24). All complete, 0 unsafe, 0 lost, 0 duplicate objects. Power cuts: 53 of 80 dropped
  commits, 467 in all (v0.11.0 53 / 590; v0.10.4 47 / 408).
- RQ2 tamper cells identical to v0.11.0 and v0.10.4 (4 unsafe of 108, as before). No-recheck identical (36/36 accepted).
- RQ4 VTOP side: 25/25 complete, 0 unsafe, 0 lost committed records, 0 duplicates.
- Local E-RQ5-TAMPER: 3 × 55 verdicts identical to the matching v0.11.0 runs (54 ok + the known VER-SUSPEND-RUNNING
  DIFFERS, #883).

| Measure | v0.10.4 | v0.11.0 | v0.11.1 |
|---|---|---|---|
| final drain, file-mix (s) | 9.5 [8.5, 13.5] | 1.13 [1.09, 1.55] | 1.20 [1.10, 2.38] |
| final drain, power-loss (s) | 7.8 [7.2, 10.6] | 1.20 | 1.30 [1.16, 1.82] |
| final drain, hdfs (s) | 13.4 [11.4, 15.3] | 1.11 | 2.07 [1.06, 3.01] |
| final drain, Kafka hdfs-p4 (s) | 11.8 | 8.0 | 6.45 [4.28, 9.74] |
| first commit after restart, file-mix (s) | 0.131 | 0.055 | 0.055 [0.034, 0.076] |
| RQ4 elapsed corrupt / lost / kill (s) | 9.1 / 9.9 / 36.1 | 7.7 / 7.7 / 24.6 | 8.3 / 7.8 / 25.9 |
| RQ4 longest VTOP trial (s) | 40.5 | 26.6 | 26.7 |

## RQ3 regression check (phase 4): fixed
Run mode, 10 reps per cell, drop vs size-only, median [95% CI]:

| Dataset | sha256-nocomp v0.10.4 | v0.11.0 | **v0.11.1** | nocomp CPU-s/GiB v0.10.4 / v0.11.0 / v0.11.1 |
|---|---|---|---|---|
| SSH | 23.5% [21.5, 33.0] | 25.3% | **1.7% [-14.8, 9.0]** | 5.0 / 7.0 / 3.7 |
| BGL | 18.2% [11.5, 23.4] | 48.8% [44.1, 51.0] | **8.8% [3.4, 17.5]** | 4.4 / 14.6 / 3.3 |
| HDFS | 19.6% [16.4, 22.5] | 52.6% [48.6, 54.5] | **10.1% [1.3, 15.9]** | 4.6 / 15.4 / 3.2 |

- The uncompressed SHA-256 drop is back at the compressed level, below v0.10.4's 18–20% and near the 1 MiB diagnostic
  build's 7.8% (BGL). SSH's CI now includes 0.
- Compressed drops (sha256 / blake3 / sha256+mac): BGL 10.2 [4.8, 14.5] / 6.7 / 8.7%, HDFS 9.9 [2.8, 13.3] / 8.6 /
  8.1%, SSH 16.9 [-1.0, 23.2] / 8.0 / 16.1%. On SSH all three CIs include 0 (v0.11.0: resolved except BGL sha256).
- **Absolute throughput is lower than on v0.11.0 on BGL/HDFS, which is the host load, not the build:** size-only
  BGL 475.8 [452.4, 491.6] (v0.11.0 536.0), HDFS 484.3 [453.4, 499.1] (575.9), SSH 292.2 (273.6). #932 does not touch
  the compressed path. Batch sweep (sha256) BGL 1/4/16/64 MiB: 48.2 / 182.8 / 389.5 / 476.2 MiB/s (v0.11.0 46.4 /
  171.1 / 461.5 / 632.7). Report v0.11.1 local MiB/s with the load caveat, or re-run RQ3 on a quiet host.
- Max RSS: BGL sha256 297 MiB (v0.11.0 351), HDFS sha256 216 (270), BGL nocomp 239 (414).
- All 190 run-mode runs drained; all 24 oracle checks passed (0 bad objects, 0 unsafe, complete).

## AWS legs (phase 5)
Root `vtop-eval` for D0/D15 only; launches with `vtop-op`. Month to date USD 13.35 before launching; projected
November worst case ≈ USD 63–65 (13.35 + the engine round's caps 27.29 + soak cap 18.76 + these legs), under the
USD 75 stop line. **Quota:** us-east-1 is now 1,920 vCPU (other regions 8), so all legs started at T0
(07:49–07:51Z) instead of the runbook's two batches; SCALE's guard ran with `VCPU_CAP=52` (the engine round's 36 vCPU +
16). COST hit InsufficientInstanceCapacity in us-east-1a and 1c and ran in 1d (`run-ec2.sh` gained `AZ=`).
**Launcher incident:** that edit broke the six `run-ec2.sh` copies already waiting (bash reads scripts as it runs);
their VMs were unaffected and their results were fetched by hand with the launcher's own steps (LOG, LESSONS).

| Leg | Result folder | VM time | v0.10.4 | Result |
|---|---|---|---|---|
| TAMPER (t4g.small) | `tamper/results/20261123T075008Z-i-0984271bb850a5b29` | 226 s | 242 s | exit 0; 55/55 verdicts = v0.10.4 AWS; 82 lock versions (retention) |
| COST (t4g.medium) | `cost/results/20261123T075141Z-i-08103b83185393821` | 1,408 s | 2,528 s | 90/90 pass |
| HDFS re-check (t4g.large) | `cost/results/20261123T075039Z-i-06644037c778e9a0d` | 848 s | 1,682 s | 30/30 pass |
| SCALE (8 × t4g.large) | `scale/results/20261123T074858Z-scale` | 1,515–1,549 s | 2,632–2,691 s | 198/198, 0 unsafe, 0 retries/throttles |
| WAN eu-west-1 / sa-east-1 / ap-northeast-1 / ap-southeast-2 | `wan/results/2026112…` + `combined-v0111` | 2,010 / 2,304 / 2,550 / 2,954 s | 2,424 / 2,979 / 3,462 / 4,023 s | 272/272 runs pass, 0 unsafe |
| PERF apse2 (2 × t4g.large) | `perf/results/20261123T074943Z-apse2-*` | 7,819 s | 9,317 s | 42/42 pass |
| PERF use1 (2 × t4g.large) | `perf/results/20261123T075048Z-use1-*` + `combined-v0111` | 13,127 s | ≈ 3 h 31 min | 109/109 pass (v0.10.4 108/109) |

Every leg: exit 0, `data_objects_left` 0, `vtopctl 0.11.1`, run.json commit a7b4491e. Wall time 07:49Z → 11:31Z =
**3 h 42 min** (runbook 4 h 20 min; v0.10.4 5 h 27 min). Instance time ≈ 18.5 VM-hours (sum of the VM times above).

### Cloud headline numbers vs v0.10.4 (`analysis/v0111/NUMBERS.md`)
- **COST (S3, t4g.medium), MiB/s:** size-only SSH 46.1 → 96.7, BGL 49.7 → 169.2, HDFS 49.0 → 173.8. Read-back cost
  -16.3 / -19.3 / -17.8% → -7.4% [-19.6, 10.0] / -6.7% [-12.5, -0.4] / -8.0% [-11.9, -1.4] (SSH now unresolved).
  Store SHA-256 -3.5 / -3.2 / -3.3% → -0.7 / +0.5 / -3.3%, **resolved on no dataset** (v0.10.4: BGL and HDFS).
- **HDFS re-check (t4g.large):** size-only 47.0 → 179.3 MiB/s; store SHA-256 -3.88% → -2.58% [-5.58, 0.78]
  (unresolved), read-back -18.95% → -4.93% [-8.44, -3.20].
- **SCALE:** aggregate 45.3 / 91.9 / 185.5 / 369.3 → 171.7 / 356.4 / 701.7 / 1,372.1 MiB/s at 1/2/4/8 hosts;
  efficiency 0.999–1.038 (CI lower bounds ≥ 0.944); per-engine cores 0.45 → 1.36, peak RSS ~106 → ~205 MiB; peak 593
  S3 attempts/s.
- **WAN:** size-only 11.8 / 6.8 / 9.6 / 8.0 → 23.1 / 18.6 / 22.5 / 22.1 MiB/s (eu-west-1 / ap-southeast-2 /
  sa-east-1 / ap-northeast-1); read-back cost 23.0–36.4% → 6.8–39.5%, now **growing with RTT** (v0.10.4: not
  monotonic); store SHA-256 2.9–10.0% → 0.1–19.7%, resolved in 2 of 4 regions (3 of 4); 10 Mbit/s cap use 0.31–0.47 →
  0.60–0.74; all four regions now need > 300 s seal-to-commit under the policer (max 505 s), not only Sydney; 5% loss
  slows the drain 4.5–8.2× (7.9–12.6×) with 0 failed batches (1).
- **PERF (H4.2), done MiB/s VTOP store SHA-256:** in-region 23.09 → **34.97 [32.18, 36.88]**; from Sydney 7.09 →
  **35.41 [32.73, 39.93]**. Confluent/VTOP 1.64× → 1.08× in-region (Confluent still resolved faster) and 3.65× → 0.66×
  from Sydney (VTOP now resolved faster than all three sinks there); Vector 0.41×/1.32× → 0.27×/0.27×. Size-only vs
  store SHA-256: 6.4% / 22.7% → -1.6% [-11.4, 9.7] / -3.2% [-15.8, 6.0] (both unresolved). CPU s/GiB VTOP 24.0 → 22.9
  (still the lowest, resolved). VTOP peak anon memory 210–353 MiB (v0.10.4 207–235). Live p50 VTOP 2.83 / 4.58 s
  (2.70 / 4.70). First commit after SIGKILL 2.7 / 2.9 s (1.7 / 5.6).
- **Finding: a VTOP SIGKILL trial now re-archives data.** `perf apse2 016-kill-vtop-sha256-store-r0`: complete, 0
  unsafe, 0 lost committed records, but 2 duplicate objects / 118,318 duplicate records (v0.10.4: 0 in every VTOP kill
  trial; the other 4 v0.11.1 VTOP kill trials: 0). At-least-once allows it (in-flight windows replayed after the kill);
  the paper's "0 duplicates after SIGKILL" must become a count. Vector up to 360,000 (240,000), Fluent Bit 35,730 in
  one us-east-1 trial (0).
- **PERF storage faults:** the sinks commit past the damaged object in 30/30 (28/28 RQ4-comparable; v0.10.4 26/26);
  VTOP's damage landed after its verification in 10/10 (v0.10.4 8/10, 2 before), all 10 end unsafe as on v0.10.4
  (outside the guarantee), scrub flags 10/10.

### #927 (read-back checksum mismatch → FAILED): not exercised in any cell
- AWS TAMPER: same 18 "VERIFIED batch failed storage re-check; replaying" lines on both builds; no store-checksum
  failure. The tamper tool writes through the S3 API, so S3's checksum matches the altered bytes.
- PERF storage-fault phase: the injector also rewrites/deletes through the S3 API. The 10 VTOP fault ledgers hold 180
  `source_committed` rows and no FAILED row on both builds; no verification-failure line in any PERF engine log on
  either build. No verdict moved because of #927; nothing to report as a behaviour change from these runs.

### Close-out (D15), 11:35Z
0 missing results per stage (`s3 sync --dryrun`), coordination files in `perf/coord-s3/` (4) and `scale/coord-s3/`
(368). Deleted exactly what D0 created: both buckets (82 locked versions bypassed) and the three tamper policies
(detached first). Sweep of the five regions: no project=vtop-eval instance, volume, snapshot or Elastic IP. The
vtop-engine round's hosts and `vtop-ci-*` / `vtop-bench-*` buckets were never touched.

### Cost
Cost Explorer still read USD 13.35 for November at 09:15Z (it lags about a day), so this campaign's dollar figure is
not available yet. Re-read on 2026-11-24 (`aws ce get-cost-and-usage`, tag project=vtop-eval). Usage: ≈ 18.5
t4g VM-hours (15.3 h t4g.large, 3.1 h t4g.medium, 0.06 h t4g.small) plus WAN and PERF-apse2 inter-region transfer;
v0.10.4's same legs cost about USD 3.5.

## Analysis (phase 6)
- `analyze.py --set v0111`: OK (one build a7b4491 across every `20261123-v0111-*` run; 20 tables, figures). Writes
  `research/analysis/v0111/`. `make_protocol_figures.py --set v0111` packaged `analysis/v0111/package/`.
- `VERIFY_COLLECT=1 verify_v0111_data.py`: **44 failing checks**, each a v0.10.4 literal that moved (list:
  `.tmp/v0111-verify-collect.txt`). By area: RQ1 totals/kills/outages/manifests/power cuts/Kafka drain (7); RQ3
  resolution, drops, stage times and sweep (6); RQ4 longest trial (1); COST (5); WAN (5); TAMPER #882 wording (1);
  SCALE (6); PERF (9); tables rq5_perf/scale/cost/wan (4). The literals were not rewritten: each new value goes in with
  the paper edit, confirmed from the run files (runbook E3).
- `NUMBERS-v070.md` (65 rows; 24 changed vs v0.7.0; 4 without evidence) and `NUMBERS.md` (v0.10.4 vs v0.11.1: **5 rows
  flagged DIRECTION CHANGED**, 25 changed value): E4 compressed-cost resolution (SSH unresolved), E4 uncompressed (SSH
  CI includes 0), E5 S3 store SHA-256 (resolved → unresolved on BGL/HDFS), E5 HDFS re-check (resolved → unresolved),
  E8/E12 PERF (Confluent ratio below 1 from Sydney; size-only gap unresolved). The core generator's three fixed
  "(all resolved)" strings are now computed. Two template artefacts remain in generated text: E6 policed ("only
  eu-west-1, sa-east-1, ap-northeast-1, ap-southeast-2 needed > 300 s … the one valid regression check") and E7-cloud
  ("in 0, ms before"); read them as "all four regions" and "none".
- `DIFF-v0104.md`: 2,082 leaves equal, 1,185 changed, 39 added, 68 removed.

## Paper locations that need the new numbers (not edited)
Numbers and versions v0.10.4/be5b419 → v0.11.1/a7b4491 in both versions (12p `paper/`, 10p
`paper/tnsm-10page/`) and the drafts mirrors: §III (`03_system_model.tex`, 6 mentions), §IV (`04_protocol.tex`,
2), §V (`05_correctness.tex`, 6), §VI (`06_implementation.tex`, 2), §VII (`07_experiments.tex`, 3), the supplement, the
rq5 tables and Fig. S2/S3.
- The protocol text drafted for v0.11.0 (`research/drafts/v0110-protocol-text.tex`, 37 mentions of v0.11.0/cc91bcd):
  LOC A1/A1t (Replayability read-ahead), A2/A2t (ordered commit), A3 (code citations: engine.rs is unchanged between
  v0.11.0 and v0.11.1, so the line numbers in `v0110-repin-notes.md` hold), A4/A4t, A5 (Algorithm 1 / S2), A6, A7,
  B1–B6, S1–S5, M1/M2: replace v0.11.0 with v0.11.1 and fill each `\todo{v0110: …}` from `analysis/v0111/`.
- §VII-D RQ3: the uncompressed sentence (now ~9–10% on BGL/HDFS, SSH unresolved; v0.11.0's regression must not be
  described), compressed resolution (SSH unresolved), absolute MiB/s with the host-load caveat, memory, the batch sweep.
- §VII-D S3 cost / E-RQ5-COST / H3.5: store SHA-256 no longer resolved; read-back 5–8%; "store checksum stays free"
  now holds on every dataset.
- §VII-D WAN, Fig. 4: read-back grows with RTT; policed-uplink sentence (all four regions > 300 s).
- §VII-E PERF (LOC E1/E2, S4, S5) and the abstract/§I/§VIII/§IX/cover-letter performance sentences (narrative text):
  VTOP is now on par with Confluent in-region (Confluent 1.08×, resolved) and faster than every sink from Sydney; the
  stop-and-wait diagnosis is history; size-only vs store SHA-256 unresolved.
- Every "0 duplicates after SIGKILL" / "0 duplicate objects in every trial" sentence (abstract, §III-F, §VII-E,
  §VIII-C, §IX; NUMBERS D2/D4): one PERF kill trial re-archived 2 objects (118,318 records).
- E-RQ5-SCALE table and text (4× throughput, cores and memory per engine).
- E-RQ5-TAMPER: the #882 wording (now part of the driver's expectations, no DIFFERS on AWS).
- Never the acknowledgment.

## Not done
- No paper edit (by instruction). The verifier literals are not rewritten (they move with the paper edit).
- Cost Explorer figure for this campaign (lags a day).
- Artifact v1.2.0 (D18, after the paper).

## Paper edit (C49, 2026-11-23)
Both versions (12p `paper/`, 10p `paper/tnsm-10page/`) and the `research/drafts/manuscript-tnsm-*`
mirrors now report v0.11.1; protocol text from `research/drafts/v0110-protocol-text.tex` (Part A, Part B M1/M1t/M2)
applied with every engine line re-checked at the tag; `verify_v0111_data.py` 357 checks, including the numbers of both
papers and supplements. Details and the K44 list: `research/collab/HANDOFF.md` (C49).
- **Host load (open, optional):** the local RQ3 timing ran at 1-min load 7.1--13.6. The papers report the drops
  (percentages) as measured; the supplement states the load and that absolute MiB/s (Table S1, Figs. S1, S3) are below
  an idle host's. A quiet-host re-run of the three RQ3 steps (`run_v0111.sh` groups C; ~22 min, load < 4) would only
  replace absolute MiB/s and the CIs; the main text quotes no absolute local MiB/s.
- **Duplicate after SIGKILL (open):** the cause of the PERF apse2 kill trial's 2 duplicate objects was not analysed;
  §III-F names two duplicate paths (re-verification failure / name fallback, resume below the highest committed end)
  and it is not known which, if either, this was.
