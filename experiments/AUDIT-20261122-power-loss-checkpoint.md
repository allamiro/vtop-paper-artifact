# Audit: power-loss cuts below SQLite's checkpoint (C46, 2026-11-22)

**Verdict: the published power-loss results are not affected.** v0.10.4: 0 of 80 cuts could have landed below a
checkpointed frame. v0.10.2: 0 of 69 cuts did, except for one cut where the chance is well under 1%. The trial
passed in either case. The harness defect is fixed for the v0.11.0 campaign (REPIN-v0110.md gate G5).

## The defect
- `vtoplab.power_loss_truncate` emulates a power loss after a SIGKILL. It keeps the WAL up to the last fsynced
  commit (VERIFIED or SOURCE_COMMITTED) and drops every later frame.
- It ignored how far SQLite had already checkpointed the WAL into `vtop.db`. A checkpoint fsyncs the WAL before it
  copies frames 1..mxSafeFrame into the main file, and it fsyncs the main file after. Those frames are durable, so a
  real power loss cannot take the ledger below them.
- A cut below that point rebuilds an old WAL prefix on top of a newer main file.
  - Sometimes SQLite reports this as `database disk image is malformed`: 3 aborted trials on 8f9bc20e,
    `.tmp/v0110-prerelease-finding/smoke-8f9bc20e.md`.
  - Sometimes the image is readable and silently mixed. In the unit test, the pre-fix cut showed 20 rows in a state
    written after the cut, and `PRAGMA integrity_check` reported rows missing from the index. Nothing in the trial
    record would show this.
- `_states_at` caught only `OperationalError`, so a malformed image aborted the trial.

## The fix (research/experiments/lib/vtoplab.py)
- `_wal_index_checkpoint` reads the WAL index (`vtop.db-shm`, which is still intact after a SIGKILL).
  - It reads mxFrame, nBackfill and nBackfillAttempted.
  - It accepts them only when both header copies agree, the header checksum and version are valid, and the salts and
    page size match the WAL on disk.
  - The floor is max(nBackfill, nBackfillAttempted). nBackfillAttempted covers a checkpoint that was interrupted
    after the WAL sync and during the copy.
- `power_loss_truncate`:
  - Never cuts below the first commit boundary at or above the floor.
  - Evaluates only the WAL prefixes above that boundary.
  - Checks the chosen image with `PRAGMA integrity_check` before truncating.
  - If the WAL index is missing or belongs to another WAL generation, it keeps the whole WAL: no NORMAL write is
    dropped at that kill. The same happens if the chosen image fails the check. Each of these cases is recorded.
- `_states_at` returns `{}` when the ledger has no table yet. It returns `None` for any other `DatabaseError`, and
  the caller skips that image.
- **The trial record is unchanged.** `power_cut` keeps the same 4 keys. The full decision goes to
  `<trial>/raw/power-cuts.jsonl`, one line per kill. It records the checkpoint fields, floor, commit frames, chosen
  cut, decision, the image check, and `cut_raised_to_floor`. That last field is true when the fix kept frames the
  pre-fix harness would have cut.
- **Test:** `research/.venv/bin/python research/experiments/lib/test_power_loss.py` runs 5 cases.
  - The main case builds a ledger whose WAL is partly checkpointed: a reader holds snapshot R, and a PASSIVE
    checkpoint copies only up to R. It checks the following:
    - The pre-fix cut lies below the checkpoint and gives a mixed image.
    - The fixed cut is at or above nBackfill.
    - The result passes `integrity_check` and equals the snapshot at the checkpoint.
  - The other cases cover:
    - an fsynced commit above the checkpoint (the cut lands on it);
    - no checkpoint (same as before the fix);
    - a missing -shm (the whole WAL is kept);
    - `_states_at` on a malformed and on an empty database.
- **The 3 aborted 8f9bc20e ledgers (copies):** the fix reads 1002/1010 (attempted 1010), 1061/1061 and 1000/1033
  (attempted 1022). It cuts at frame 1010, 1061 and 1022, and every image passes `integrity_check`.

## Published cuts: how they were classified (`rq1-source-safety/code/power_cut_audit.py`)
Pre-fix runs kept only `{wal_bytes, kept_bytes, commits, dropped_commits}` per kill. The -shm of each kill is gone,
so no cut can be checked directly. The audit therefore uses facts that hold for every v0.10.x build, all read in the
engine source at v0.10.2 and be5b419:
- The engine uses a sqlx SQLite pool with no explicit checkpoint, so SQLite's default `wal_autocheckpoint` of 1000
  frames applies.
- Pages are 4 KiB. Every cut sits on a 4,120-byte frame boundary.
- An auto-checkpoint runs only after a commit that leaves at least 1000 frames in the current WAL generation.
- A WAL restart, which needs a complete checkpoint, starts a new generation with nBackfill = 0.

| Class | Rule | Why it is safe |
|---|---|---|
| no commit dropped | `dropped_commits == 0` | Nothing committed was removed, so no mix is possible. |
| WAL below 1000 frames | WAL file < 32 + 1000 × 4,120 bytes | The WAL never reached the auto-checkpoint threshold since it was created or last cut. |
| possible | the WAL file reached 1000 frames and commits were dropped | A checkpoint ran in that life. The cut is below it only if the current generation itself reached 1000 committed frames, so the dropped commits must hold ≥ 1000 − kept frames. |

| Set (`analyze.py` SETS) | Power cuts | No commit dropped | WAL < 1000 frames | Possible |
|---|---|---|---|---|
| v0104: `results/20261122-v0104-crash` | 80 | 33 | 47 | **0** |
| v0102: `results/20261121-v0102-crash` | 69 | 46 | 5 | 18 |

**v0.10.2, the 18 "possible" cuts.** Kill indexes are 0-based positions in `events`, as the script prints them. Commit sizes were measured on the same v0.10.2 build with the fixed harness:
6,412 commits, 1 to 15 frames each, mean 5.3 (calibration run below).
- **16 cuts are excluded.** For a checkpoint to lie above the cut, the dropped commits would need ≥ 84 frames each
  on average.
- **t01, kill index 1, is excluded.** It dropped 2 commits, which would need ≥ 34 frames together. The largest pair of
  consecutive commits measured was 22 frames, and 0 of 6,342 pairs reached 34.
- **t03, kill index 1, is unlikely to be affected.** It dropped 4 commits, cut at frame 968, with a WAL
  file of 1004 frames.
  - For a checkpoint to lie above the cut, those 4 commits would need ≥ 32 frames, and the WAL would have to be in
    its first generation of the life.
  - 4-commit runs reach 32 frames in 50 of 6,203 cases (0.8%).
  - In the calibration run, 0 of 37 kills with a ≥ 1000-frame WAL had a checkpoint in the current generation.
  - So the chance is well under 1%.
  - If it was affected anyway: the trial still finished complete, with 0 unsafe commits and 0 lost bytes. That kill
    would then have emulated a state no power loss can produce, which is a harness artifact and not an engine
    fault. The verdict cannot change to a failure, because the trial already passed. At worst, v0.10.2 has 68 valid
    power-loss emulations instead of 69.

## Runs with the fixed harness
- **8f9bc20e quick check** (the C46 acceptance run):
  - Command: `ledger_contiguity.py run --scenarios power-loss --trials 10 --kills 3 --seed 20261124`. This is the
    seed of the a2 set that aborted at t02. Output: `.tmp/v0110-prerelease-finding/smoke-8f9bc20e-fixed/`.
  - **Result: 10 of 10 trials completed, with no harness abort.**
    - 0 unsafe commits, 0 lost bytes, all trials complete.
    - 30 cuts, all images `ok`, no fallbacks.
    - Ledger contiguity: 0 holes in 40 snapshots.
  - No cut needed raising: every one of the 11 kills with a ≥ 1000-frame WAL found a restarted generation.
- **v0.10.2 calibration**, the published build with the published plan:
  - Command: `exp_crash.py --scenarios power-loss --trials 10 --kills 8 --seed 20261110`. Output:
    `.tmp/power-loss-calibration/v0102/`.
  - **Result: 10 of 10 trials completed**, with 0 unsafe commits and 0 lost bytes.
  - 80 cuts, all images `ok`. In 37 of them the WAL had reached 1000 frames, and in 0 of those did the current
    generation hold a checkpoint.
- **How rare the condition is.** It needs a kill after the commit that takes a generation past 1000 frames and
  before the next write restarts the WAL.
  - The pre-fix 8f9bc20e smoke hit it 3 times in roughly 26 kills with a large WAL.
  - The fixed runs hit it 0 times in 48 such kills.
  - So the floor branch is mostly exercised by the unit test and by the 3 aborted ledgers.

## Reproduce
```
research/.venv/bin/python research/experiments/lib/test_power_loss.py
research/.venv/bin/python -I research/experiments/rq1-source-safety/code/power_cut_audit.py \
  research/experiments/rq1-source-safety/results/20261122-v0104-crash \
  research/experiments/rq1-source-safety/results/20261121-v0102-crash
```
