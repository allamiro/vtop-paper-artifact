# D18 re-pin to vtop-engine v0.11.0: status of the LOCAL part (2026-11-23)

**Summary.** The release is verified. Gate G1b/G5 passed on the released binary. Every local campaign ran and finished
(exit 0). The AWS legs have not been run: the admin login has expired, and they wait for the author.
`analyze.py --set v0110` has **not** been run, because it refuses the PLACEHOLDER cloud folders by design. Runbook:
`REPIN-v0110.md`. Release facts: `research/state-machine/v0110-repin-notes.md`.

The author's condition has two parts. Both are met for the local part:
- The bug fixes are in the tag: #924, #923 and #927 are ancestors of cc91bcd1.
- Our tests pass on the RELEASED binary: the gate, then every local campaign with 0 unsafe and 0 lost.

## Release
| Item | Value |
|---|---|
| Tag | v0.11.0, tag object 273a7603, commit **cc91bcd1ca656c3011713810d8e5e52f41da3711** (pin `cc91bcd`) |
| SHA256SUMS | c60b7006af1169344c82ca98c5cd93645b750c431286677537577a98915e405c; 6/6 downloaded files OK |
| darwin tarball | 04aba8e70df751ffe0ed010312735dc5fb7dc3f4f5d9f3bdb8fa4ea0e26a892d (vtopctl 76982065…441a, `vtopctl 0.11.0`) |
| aarch64 gnu tarball (VM pin) | 05bbc2c9bb9cc7caddb62906c823c8dbdc62a001e047b7b963a97011d1532070 |
| x86_64 gnu tarball | 1ec8165a8da70556e63bb3f532a54f9c5ce2103b64e8bed8289e4406cc96509e |
| cosign v3.1.4 verify-blob | Verified OK for all 3 (release.yml@refs/tags/v0.11.0, GitHub Actions issuer) |
| Ancestors of cc91bcd1 | #924 a6e15795, #923 c722e8ef, #927 3936ebd3 (compare: ahead, behind 0). engine.rs at the tag = PR #924 8f9bc20e + #896 |
| norecheck ablation | built from cc91bcd1 + norecheck-v0.10.patch (patch applied cleanly), 1 min 26 s; vtopctl 011a9d63…e5b3 |

## Gate G1b / G5 (released darwin binary): PASS
Evidence: `.tmp/v0110-release-gate/GATE.md` (git-ignored; per-trial table, contiguity JSON, ledger snapshots, engine
logs). Harness: fixed power-loss cut (4846e1b; `test_power_loss.py` 5 passed) and `ledger_contiguity.py`. Run
05:01:01Z–05:03:22Z.

| Scenario | Trials x kills | Committed | Complete | Unsafe | Lost bytes | Contiguity holes (snapshots) | Harness aborts | `not found: batch` |
|---|---|---|---|---|---|---|---|---|
| power-loss | 10 x 3 | 10/10 (197–199 rows) | 10/10 | 0 | 0 | 0 (40) | 0 | 0 |
| file-mix | 10 x 3 | 10/10 (197–201) | 10/10 | 0 | 0 | 0 (40) | 0 | 0 |
| spool-mix | 2 x 3 | 2/2 (75, 78) | 2/2 | 0 | 0 | 0 (8) | 0 | 0 |

All 30 power cuts wrote `raw/power-cuts.jsonl` with image ok. One cut (power-loss t03, life 0) was raised to a
checkpoint floor (nBackfillAttempted 13). It is the first real trial to take the C46 floor branch, and that trial
passed.

## Pins (repin.sh --apply, same digests; dry-run diff in `.tmp/v0110-release-gate/repin-dryrun.diff`)
The script rewrote 10 files:
- the seven `rq5-cloud/*/user-data*.sh` pins;
- the `vtoplab.py` BUILDS entry `v0.11.0 → cc91bcd`;
- `run_v0110.sh` (`ENGINE_COMMIT=cc91bcd`);
- `verify_v0110_data.py` (`BUILD = "cc91bcd"`).

`analyze.py` already had `V0110_DATE = "20261123"`. `bash -n` and `--check-params` passed.

## Local campaigns (`PARALLEL=1 run_v0110.sh`, exit 0, `campaign-v0110*.txt`)
Run 05:06:26Z–05:43:02Z, **36.6 min** in total. The same steps took about 64 min of work on v0.10.4, plus quiet-host
waits.

| Step | Folder (`research/experiments/…`) | Start–end (UTC) | Wall | v0.10.4 wall |
|---|---|---|---|---|
| RQ1 crash/outage/power loss | `rq1-source-safety/results/20261123-v0110-crash` | 05:06:26–05:11:43 | 5.3 min | 9.6 |
| RQ2 tamper (108) | `rq2-corruption-recovery/results/20261123-v0110-tamper` | 05:11:43–05:16:49 | 5.1 min | 6.0 |
| RQ2 no-recheck (36) | `rq2-corruption-recovery/results/20261123-v0110-norecheck` | 05:16:49–05:18:31 | 1.7 min | 2.0 |
| RQ1 Kafka (in parallel with A) | `rq1-source-safety/results/20261123-v0110-kafka` | 05:06:26–05:11:14 | 4.8 min | 6.8 |
| RQ4 VTOP side (25) | `rq4-baselines/results/20261123-v0110-rq4` | 05:11:14–05:18:33 | 7.3 min | 9.7 |
| RQ3 run-mode variants (150) | `rq3-cost-ablation/results/20261123-v0110-cost-run` | 05:18:33–05:29:09 | 10.6 min | 15.5 |
| RQ3 batch sweep (40, same folder) | same | 05:29:09–05:37:15 | 8.1 min | 9.5 |
| RQ3 per-stage (72) | `rq3-cost-ablation/results/20261123-v0110-cost` | 05:37:15–05:43:02 | 5.8 min | 5.3 |
| E-RQ5-TAMPER local macOS | `rq5-cloud/tamper/results/20261123-local-minio-v0110` | 05:06:54–05:09:10 | 2.3 min | 2.2 |
| E-RQ5-TAMPER local macOS rep2 | `…/20261123-local-minio-v0110-rep2` | 05:09:10–05:11:24 | 2.2 min | 2.2 |
| E-RQ5-TAMPER Linux (al2023 container, aarch64 gnu tarball) | `…/20261123-local-al2023-linux-v0110` | 05:12:09–05:14:29 (driver 05:12:29–05:14:29; one aborted start 05:11:33–05:11:59, below) | 2.3 min incl. setup | 2.2 |

The RQ3 wall times include each step's 60-second quiet check. The 1-minute load before each timing step was 2.31,
3.95 and 2.82. The 1-minute load must be below 4, so each step passed it at the first check.
- The Mac was not otherwise idle. Another project's immich stack was up the whole time; its Docker VM used about 65% of
  one core. It was left alone.
- The RQ4 harness leaves its `rq4-kafka` and `rq4-minio` containers running. They are this project's, so they were
  stopped (not removed) after RQ4 and before the RQ3 runs.
- The local tamper MinIO `tamper-minio-c47` was removed after the three runs.
- The tamper runs overlapped groups A and B, as the runbook allows (own MinIO on 19300). They ran one after another
  because the suspend-versioning cases toggle the shared `susp` bucket.

## Headline local numbers vs v0.10.4 (from the run files and a scratch local-only analysis)
Source:
- the run files above;
- `.tmp/v0110-local-preview/summary.json`: analyze.py's `rq1_crash`, `rq2`, `rq2_norecheck`, `rq3` and `rq4` only,
  with a copy of SETS["v0110"] minus its cloud keys;
- its diff against `analysis/v0104/summary.json`: `.tmp/v0110-local-preview/DIFF-v0104.md`.

The one-build assertion passed (`cc91bcd`). This preview is not `analysis/v0110/`, so nothing below is in the paper yet.

**Safety (RQ1, RQ2, RQ4): unchanged.**
- RQ1 files: file-mix 10/10 (80 kills), spool-mix 10/10 (65), power-loss 10/10 (80 cuts) and hdfs 5/5 (40). All are
  complete, with 0 unsafe, 0 lost and 0 duplicate objects.
  - Power cuts: 53 of 80 dropped commits, 590 commits dropped in total (v0.10.4: 47 of 80, 408). 4 cuts were raised
    to a checkpoint floor, and all 80 images were ok.
- RQ1 Kafka: ssh-p1 8/8 (18 kills) and hdfs-p4 6/6 (24). All complete, with 0 unsafe, 0 lost and 0 duplicate records.
- **Fewer kills.** spool-mix had 65 kills (v0.10.4: 78) and Kafka ssh-p1 had 18 (21). This is harness behaviour:
  `exp_crash.py:107` stops killing once the source has drained, and v0.11.0 drains sooner. Report the counts as run.
- RQ2 tamper: per (variant, mutation, outcome, final state), identical to v0.10.4:
  - detected 92, accepted 16, 4 unsafe and 4 incomplete;
  - the size-only and strong same-size cells are the same as before.
- RQ2 no-recheck: identical, 36/36 accepted and 24 unsafe. Only the patched source hash differs.
- RQ4 VTOP side: corrupt 10/10, lost 10/10 and kill 5/5 complete, 0 unsafe, 0 lost committed records. Median elapsed
  times: corrupt 9.1 → 7.7 s, lost 9.9 → 7.7 s, kill 36.1 → 24.6 s.
- E-RQ5-TAMPER local: in all 3 × 55 cases, the observed verdicts equal those of the matching v0.10.4 run.
  - Each run: 54 ok + 1 DIFF, which is the known VER-SUSPEND-RUNNING difference (1 write after suspension, #883).
  - The only `match` changes are MAC-SWAP-ON/OFF `vm_*`. That is the driver's expectation fix for #882. The v0.10.4
    macOS runs predate it, and the v0.10.4 Linux run already had it.

**Recovery and drain (RQ1), median with 95% CI.**

| Scenario | final drain, v0.10.4 | final drain, v0.11.0 |
|---|---|---|
| file-mix | 9.5 s [8.5, 13.5] | 1.13 s [1.09, 1.55] |
| power-loss | 7.8 s | 1.20 s |
| hdfs | 13.4 s | 1.11 s |
| Kafka hdfs-p4 | 11.8 s | 8.0 s |

First commit after a restart (file-mix): 0.131 → 0.055 s.

**Cost (RQ3, run-mode steady-state MiB/s, median [95% CI], 10 reps): pipelining roughly doubles to triples
throughput.**

| Dataset | size-only, v0.10.4 | size-only, v0.11.0 | sha256, v0.10.4 | sha256, v0.11.0 |
|---|---|---|---|---|
| SSH | 198.8 | 273.6 | 180.1 | 250.2 |
| BGL | 207.1 | 536.0 [494.3, 558.9] | 186.4 | 494.6 [482.6, 500.4] |
| HDFS | 207.5 | 575.9 [531.1, 596.0] | 186.2 | 506.6 [503.7, 517.7] |

Batch sweep (sha256), BGL: 1 MiB 36.7 → 46.4, 4 MiB 111.0 → 171.1, 16 MiB 229.1 → 461.5, 64 MiB 310.6 → 632.7.

Verification throughput drop against size-only, in % [95% CI]:

| Dataset | sha256 | blake3 | sha256+mac | sha256-nocomp | sha256-nocomp, v0.10.4 |
|---|---|---|---|---|---|
| SSH | 8.6 [3.7, 12.1] | 9.3 | 8.8 | 25.3 | 23.5 |
| BGL | 7.7 [-0.5, 12.1] | 9.3 | 10.1 | **48.8 [44.1, 51.0]** | 18.2 |
| HDFS | 12.0 [3.1, 15.0] | 12.2 | 13.2 | **52.6 [48.6, 54.5]** | 19.6 |

- v0.10.4 range for comparison: sha256/blake3/mac 6.9–11.1% on every dataset.
- The BGL sha256 CI now includes 0.
- **Finding to check before it enters the paper:** the uncompressed path did not speed up like the others (BGL
  169.5 → 274.5, HDFS 166.8 → 273.1 MiB/s), and its CPU rose from 4.4–4.6 to 14.6–15.4 CPU-s/GiB on BGL/HDFS. The
  compressed variants fell from 3.6–3.9 to 3.0–3.5. SSH nocomp: 5.0 → 7.0.
- **Memory (max RSS) is up 1.5–2.8x in the variant runs (1.2–3.0x across the batch sweep):** BGL sha256 174 → 351 MiB, HDFS 115 → 270, SSH 84 → 129, BGL nocomp
  171 → 414.
  - That fits the runbook's note that up to width × max_bytes of sealed data is now in flight.
  - Report memory as measured.
- Per-stage (process-once): object upload ms per batch went down (SSH sha256 12.9 → 11.5, size-only 15.8 → 8.9) and
  state write went down (1.0 → 0.2–0.5 ms).
  - `verify_ms` now overlaps `manifest_upload_ms` (F1.5/F2), so the stacked Fig. S2 needs its caption note.
- Oracle checks: all 24 passed, and all 190 run-mode runs drained.

## #927: not exercised locally (the expected behaviour change did not appear, and should not have)
- #927 changes the verdict only when a store returns bytes that fail **its own** `x-amz-checksum-*` during the
  verification read-back.
- No local cell does that, on either build: `grep` finds no "failed the checksum the store sent" (v0.11.0) and no
  streaming/checksum-mismatch I/O error (v0.10.4) in any tamper or RQ4 log.
  - The RQ2 cells use LocalFS.
  - The local tamper cases rewrite objects through the S3 API, so the store's checksum matches the new bytes.
  - The RQ4 fault proxy flips a byte in the stored object. VTOP's own BLAKE3 read-back catches it, as on v0.10.4:
    `object verification failed: stored content BLAKE3 mismatch`, then a replay. The ledger shows 1 replay_required
    row per trial on both builds.
- New on v0.11.0 in the same RQ4 corrupt trials: the next window was already VERIFIED while the corrupted one failed.
  It was held (`commit_held_back`, then "a VERIFIED range … is waiting") and committed after the replay. This is the
  pipelined path at work.
  - The final state is unchanged, except that 19 rows are committed instead of 18.
- So the #927 change can only show in the AWS legs that serve altered bytes: TAMPER on S3, and the PERF storage-fault
  phase. Check those legs for FAILED rows and `vtop_verification_failures_total` increments where v0.10.4 left a batch
  in flight.

## What failed or was changed
- **The first Linux tamper container start failed.** It exited with code 141 before `tamper.py` started: the setup
  script ran `ldd --version | head -1` under `pipefail`. It was fixed to use `sed -n 1p` and re-run. No result was
  affected, and the output folder was empty before the re-run.
- **Paths in two run.json files.** The two macOS tamper `run.json` files had absolute paths: the vtopctl path and the
  scratch input. They now record the vtopctl repo-relative and the input as `<scratch>/…`, with a `paths_note` field.
  No other field changed. (The v0.10.4 run.json kept its absolute path.)
- **No contiguity check in the full RQ1 campaign.** It ran without per-kill ledger snapshots: `run_v0110.sh` calls
  `exp_crash.py` directly, as the runbook orders, and the trial format is unchanged. The contiguity check covers only
  the gate (88 snapshots).
- Nothing else failed.

## What the AWS legs need (REPIN-v0110.md D0–D2)
1. Author: `aws login` for the root profile `vtop-eval` (it has expired) and an explicit "go".
2. D0: recreate the study bucket `vtop-eval-XXXXXXXXXXXX`, the lock bucket, its lifecycle and the three tamper
   policies. All were deleted at the D15 close-out. Then stage the inputs (SSH/BGL/HDFS archives).
3. D1, with the operator `vtop-op`:
   - T0: SCALE, plus WAN ×4 and PERF apse2. Check the ap-southeast-2 concurrency of WAN and PERF.
   - After SCALE: COST, TAMPER, HDFS re-check and PERF use1.
   - The pins are already v0.11.0 / cc91bcd1 / gnu 05bbc2c9.
   - Expect about 4 h 20 min and about USD 3–4.
4. After each leg, check:
   - `exit.json` has rc 0 and data_objects_left 0;
   - `vtopctl-version.txt` = 0.11.0;
   - `run.json` names cc91bcd1;
   - the leg's analyzer has been run;
   - TAMPER is analyzed together with the three local folders above.
5. Then:
   - fill `SETS["v0110"]` and `verify_v0110_data.py` PLACEHOLDERs;
   - `analyze.py --set v0110`;
   - `VERIFY_COLLECT=1 verify_v0110_data.py`;
   - NUMBERS, DIFF and figures;
   - paper (E1–E10);
   - D2 close-out.
