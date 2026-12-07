# Re-pin to vtop-engine v0.11.0 (decision D18): runbook

Prepared on 2026-11-22 before the tag existed. The engine was read at `main` 08e072a0 and at PR #924
(head 260401d2, open at the time of writing). Method: the D16 re-pin to v0.10.4 (commits 9c2b1f8, f49baa6, 200bea6,
eb15ebf, f67706f, 902479d) step by step. Nothing in this file is a v0.11.0 result. Every number below is either a
v0.10.4 measurement (marked) or a plan.

## 0. Gates: check these before anything else

| Gate | What to check at the tag | If it fails |
|---|---|---|
| G1 | **The tag contains the #924 ledger-row fix** (`a window's ledger row is written when it is queued, in seal order`). Run `git -C .tmp/vtop-engine-next fetch --tags && git -C .tmp/vtop-engine-next log --oneline v0.11.0 \| grep -i "ledger row is written when it is queued"`, and check that `grep -n "fn record_queued" crates/vtop-cli/src/engine.rs` matches at the tag. | **Stop. Do not re-pin.** Main 08e072a0 lost data in our own RQ1 smoke (section F1.4). |
| G1b | **The #924 fix commits at all.** At PR head 260401d2 (2026-11-22) it does not. `record_queued` (engine.rs:917) and the task (`process_until_verified`, :1060) each call `build_batch_id`, which stamps `Utc::now()` and a random UUID (vtop-core batch.rs:271-277). So the task updates a row id that was never inserted. Our crash smoke on that build logged `process cycle error: not found: batch …` on every cycle, with 0 commits in 5 lives (`.tmp/v0110-prerelease-finding/smoke-pr924/`). The PR says it was written without a local build. At the tag, run `exp_crash.py --scenarios file-mix --trials 1 --kills 2` (under 1 min) against the release binary before anything else. | Stop. Report to the maintainers: the id from `record_queued` must be handed to the task. |
| G2 | The author accepts that D18 is **not numbers-only**. Pipelining (#892/#895) changes §IV-C, Algorithm 1 (12p: §IV, 10p: supplement Algorithm S2), the §V proof sketch and model scope, and the PERF narrative (section F1.5). | Stay on v0.10.4 (D16), or re-pin numbers only and say in §IV that the paper describes the v0.10.4 cycle. Both are author decisions. |
| G3 | The bounded model covers the pipelined path, or the paper scopes the model to the v0.10.4 cycle (section F1.3). | Run the model with the v010 rules only and say so in §V. |
| G4 | The maintainer's harness-facing change list at the tag matches section F2. Look in particular for #866 (SQLite migrate-only), #896 (read path) and #762 (gateway compression), which were open on 2026-11-22. | Re-read F2 for each new item before running. |
| G5 | The power-loss harness respects SQLite's checkpoint (C46, 2026-11-22). Before C46, `vtoplab.power_loss_truncate` could cut the WAL below frames SQLite had already checkpointed into vtop.db; 3 power-loss trials on 8f9bc20e aborted with "database disk image is malformed" (`.tmp/v0110-prerelease-finding/smoke-8f9bc20e.md`). Check: `research/.venv/bin/python research/experiments/lib/test_power_loss.py` passes, and every power-loss trial writes `raw/power-cuts.jsonl`. Audit of the published cuts: `AUDIT-20261122-power-loss-checkpoint.md`. | Do not run the power-loss scenario. |

## A. Verify the release (10 min)

As for v0.10.4 (rq5-cloud/LOG.md, "Re-pin to v0.10.4"; cost/README.md "Pin the release"):

```bash
cd ~/Desktop/GIT-PROJECTS/VTOP-Paper
T=v0.11.0; V=${T#v}; D=.tmp/vtop-engine-$T-dl; mkdir -p "$D"
gh release view "$T" -R allamiro/vtop-engine --json tagName,publishedAt,targetCommitish
COMMIT=$(gh api repos/allamiro/vtop-engine/commits/$T --jq .sha); echo "$COMMIT"
gh release download "$T" -R allamiro/vtop-engine -D "$D" -p SHA256SUMS \
  -p "vtop-engine-$V-aarch64-unknown-linux-gnu.tar.gz*" -p "vtop-engine-$V-aarch64-apple-darwin.tar.gz*"
(cd "$D" && shasum -a 256 -c --ignore-missing SHA256SUMS)
for t in aarch64-unknown-linux-gnu aarch64-apple-darwin; do
  cosign verify-blob "$D/vtop-engine-$V-$t.tar.gz" --bundle "$D/vtop-engine-$V-$t.tar.gz.sigstore.json" \
    --certificate-identity "https://github.com/allamiro/vtop-engine/.github/workflows/release.yml@refs/tags/$T" \
    --certificate-oidc-issuer https://token.actions.githubusercontent.com
done
tar -xzf "$D/vtop-engine-$V-aarch64-apple-darwin.tar.gz" -C "$D" && "$D/vtop-engine-$V-aarch64-apple-darwin/vtopctl" --version
GNU=$(grep "aarch64-unknown-linux-gnu.tar.gz$" "$D/SHA256SUMS" | cut -d' ' -f1)
DARWIN=$(grep "aarch64-apple-darwin.tar.gz$" "$D/SHA256SUMS" | cut -d' ' -f1)
SUMS=$(shasum -a 256 "$D/SHA256SUMS" | cut -d' ' -f1)
```

Then record in `rq5-cloud/LOG.md` and in a new `research/state-machine/v0110-repin-notes.md`: the tag commit, the
three digests, the cosign result, and the result of `git log --oneline v0.10.4..v0.11.0` with the commit, hold-back,
rewind, verification and ledger rows flagged (template: `v0104-repin-notes.md`). Then check G1 and G4.

## B. Every engine pin (rewritten by `repin.sh`)

`research/experiments/repin.sh` rewrites all of them in one go. It is a dry run by default and prints a diff. With
`--dl` (default `.tmp/vtop-engine-<tag>-dl`) it cross-checks the digests against the downloaded SHA256SUMS and
tarballs. With `--apply` it writes the files, then runs `bash -n` on every user-data script and `--check-params` on
the four that have no SESSION.

```bash
research/experiments/repin.sh --tag v0.11.0 --commit "$COMMIT" --gnu-sha256 "$GNU" --darwin-sha256 "$DARWIN" \
  --sums-sha256 "$SUMS" --date "$(date -u +%Y%m%d)"            # read the diff
research/experiments/repin.sh ... --apply                       # same arguments
```

| File:line (at C43) | Pin |
|---|---|
| `research/experiments/rq5-cloud/cost/user-data.sh:10-13` | comment, `VTOP_VERSION`, `VTOP_COMMIT`, `TARBALL_SHA256` (gnu) |
| `research/experiments/rq5-cloud/cost/user-data-hdfs-recheck.sh:10-13` | same |
| `research/experiments/rq5-cloud/wan/user-data.sh:11-14` | same |
| `research/experiments/rq5-cloud/tamper/user-data.sh:13-15` | same, no comment line |
| `research/experiments/rq5-cloud/scale/user-data.sh:17-19` | same |
| `research/experiments/rq5-cloud/perf/user-data-broker.sh:21-23` | same |
| `research/experiments/rq5-cloud/perf/user-data-sink.sh:15-17` | same |
| `research/experiments/lib/vtoplab.py:47-48` | `BUILDS`: a `"v0.11.0"` entry is added after `"v0.10.4"` (darwin binary, 7-hex commit) |
| `research/experiments/run_v0110.sh:21-22` | `D=<date>-v0110`, `ENGINE_COMMIT` |
| `research/analysis/scripts/analyze.py:55` | `V0110_DATE` |
| `research/analysis/scripts/verify_v0110_data.py:44-46` | `V0110_DATE`, `BUILD`, `VERSION` |

Not rewritten on purpose:
- `rq5-cloud/smoke/user-data.sh:10-13` is the archived v0.10.1 smoke.
- `run_v0104.sh`, `verify_v0104_data.py`, `make_numbers_v0104*.py` and `analyze.py` `SETS["v0104"]` stay, because
  v0.10.4 is archived.
- Version mentions in comments and READMEs (`tamper.py:795`, the stage READMEs' "Pin the release" sections, and the
  `vtop-aws-experiments` skill, which still says v0.10.1) are docs. Update them with the LOG entry.
- `research/artifact/` is the v1.2.0 job after the paper (D18).
- The v0.11.0 **norecheck** ablation build: `research/experiments/rq2-corruption-recovery/build_norecheck.sh v0.11.0`
  builds it (about 3 min). `norecheck-v0.10.patch` applies cleanly to main 08e072a0 (`git apply --check`). Recovery is
  unchanged by #892, so the patch's meaning is unchanged. Check again at the tag.
- Paper code citations (LaTeX comments only, no visible text). Re-map them at the tag:

  | Cited at v0.10.4 | At main 08e072a0 | Note |
  |---|---|---|
  | `fail!` engine.rs:891 | 1025 | |
  | `recover()` :4931 | 5492 | |
  | commit call sites :2455 (cycle) / :3787 (later-pass) / :5560 (recovery) | 2656 / 4172 / 6121 | |
  | "awaited, then sorted by read order" :4278, :4288 | **gone** | Now `settle_inflight` :4877 (seal-order `VecDeque` per source type) |
  | `failed_from` / hold :4339-4384 | `settle_inflight` :4897-4990, `commit_held_back` :4975 | |
  | `held_in_process` :6665, `held_row_may_settle` :6701, `lowest_rewind_per_unit` :6730 | 7230, 7266, 7295 | |
  | `count_refused_replay` :5426 | 5987 | |
  | `window_marker` :6829 | 7394 | |
  | `LEASE_TTL_SECS` :55 | 55 | |
  | state_machine.rs:138-149, sqlite_store.rs:626/:502/:1312, store.rs:142, base.rs:346/:26, batch.rs:357 | unchanged | |
  | kafka_source.rs `resume_end` :954-990 (982), `commit_progress` :3686, `replay_from_markers` :3821 | 1013, 3717, 3852 | |
  | syslog_spool_source.rs:807 | `commit_progress` 763 → 859 | |
  | file_source.rs:3812-3840 | unchanged file | |

  PR #924 moves engine.rs lines again. Re-run the lookup at the tag (`git show v0.11.0:<file> | grep -n <symbol>`).

## C. Local campaigns (this Mac, 18 cores)

Run them with `research/experiments/run_v0110.sh`, which mirrors `run_v0104.sh`: same datasets, trials, seeds and
cells, new `<date>-v0110-*` folders. It refuses to start until `repin.sh --apply` has set the commit, the binary
reports `vtopctl 0.11.0`, and the ablation is built.

```bash
research/experiments/rq2-corruption-recovery/build_norecheck.sh v0.11.0    # ~3-4 min (v0.10.4: 4m07s)
docker ps   # port 9092 must be free for RQ1-Kafka and RQ4: on 2026-11-22 rq4-kafka/rq4-minio were still up
PARALLEL=1 research/experiments/run_v0110.sh 2>&1 | tee research/experiments/campaign-v0110.txt
```

Durations of the same steps on v0.10.4 (`campaign-v0104.txt`, 2026-11-22). Pipelining can shorten them.

| Step | v0.10.4 wall | Parallel group |
|---|---|---|
| RQ1 crash/outage/power loss (4 scenarios × 10 trials × 8 kills) | 9.6 min | A |
| RQ2 tamper (ssh, linux × 2 reps, 108 trials) | 6.0 min | A, after crash |
| RQ2 no-recheck ablation | 2.0 min (+ 4 min build) | A |
| RQ1 Kafka (ssh-p1 × 8, hdfs-p4 × 6) | 6.8 min | B (port 9092) |
| RQ4 VTOP side (25 trials) | 9.7 min | B, after Kafka |
| RQ3 run-mode variants (150 runs) | 15.5 min + quiet-host wait (89 min on 2026-11-22) | alone, last |
| RQ3 batch sweep | 9.5 min + wait | alone |
| RQ3 per-stage (process-once) | 5.3 min + wait | alone |

Sequential is about 64 min of work. With `PARALLEL=1`, A takes about 18 min and B about 17 min side by side, so the
total is about 50 min plus the waits for a quiet host. On 2026-11-22 those waits added 1 h 42 min, because the AWS
legs and other agents loaded the Mac. Group A and group B do not share ports or folders. Timing never runs with
anything else. Keep other heavy jobs off this Mac until the RQ3 steps are done.

**RQ2 local tamper on macOS and Linux** (E-RQ5-TAMPER local runs, about 2.2 min each on v0.10.4). These can run in
parallel with groups A and B: they use their own MinIO on port 19300. Follow `rq5-cloud/tamper/README.md` "Local
test":

```bash
docker run -d --name tamper-minio-c43 -p 127.0.0.1:19300:9000 -e MINIO_ROOT_USER=tamperlab \
  -e MINIO_ROOT_PASSWORD=tamperlab-secret vtop-minio:RELEASE.2025-09-07T16-13-09Z server /data
# create buckets plain, locked (Object Lock) and susp, as in the README
for n in local-minio-v0110 local-minio-v0110-rep2; do
  AWS_ACCESS_KEY_ID=tamperlab AWS_SECRET_ACCESS_KEY=tamperlab-secret AWS_REGION=us-east-1 python3 -I \
    research/experiments/rq5-cloud/tamper/tamper.py \
    --vtopctl .tmp/vtop-engine-v0.11.0-dl/vtop-engine-0.11.0-aarch64-apple-darwin/vtopctl --input <dir>/ssh.log \
    --plain-bucket plain --lock-bucket locked --susp-bucket susp --prefix ${n#local-minio-v0110} \
    --out research/experiments/rq5-cloud/tamper/results/$(date -u +%Y%m%d)-$n --work <scratch> \
    --endpoint http://127.0.0.1:19300
done
```

The Linux run uses an `amazonlinux:2023` container with Python 3.11, boto3 1.44.0, zstandard 0.25.0 and blake3
1.0.11. It runs the gnu tarball (digest checked inside), `--endpoint http://<minio bridge IP>:9000` and
`--prefix linux1`, with output in `<date>-local-al2023-linux-v0110` (as recorded in
`20261122-local-al2023-linux-v0104/run.json`). Use the 3,145,699-byte SSH slice, alone in its directory.

Analyze each folder with `research/experiments/rq5-cloud/tamper/analyze.py`.

## D. AWS legs

**Identity.** Root profile `vtop-eval` (`aws login`, the author) only for setup and close-out: buckets, IAM policies,
Cost Explorer. Every launch uses the operator profile **`vtop-op`**
(`export AWS_PROFILE=vtop-op AWS_REGION=us-east-1`). Its policy allows t3/t4g micro to large only, in us-east-1 plus
the four WAN regions (D8). Every leg below is t4g. **Ask the author for "go" first** (skill step 1).

### D0. Recreate what the D15 close-out deleted (root, about 10 min)

The study bucket was deleted on 2026-11-22 (LOG.md, "AWS close-out after the v0.10.4 re-pin"):

```bash
export AWS_PROFILE=vtop-eval AWS_REGION=us-east-1; B=vtop-eval-XXXXXXXXXXXX
aws s3api create-bucket --bucket $B
aws s3api put-public-access-block --bucket $B --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
aws s3api put-bucket-tagging --bucket $B --tagging 'TagSet=[{Key=project,Value=vtop-eval}]'
```

The lock bucket and the three tamper policies come next, exactly as in
`rq5-cloud/tamper/iam-and-bucket-change.md` (create-bucket `--object-lock-enabled-for-bucket`, public-access block,
tag, lifecycle `tamper/iam/lock-bucket-lifecycle.json`, and the policies from `tamper/iam/*.json`, attached to role
`vtop-eval-ec2` and user `vtop-eval-operator`).

Then stage the inputs (operator) and run the read-only pre-flight:

```bash
export AWS_PROFILE=vtop-op AWS_REGION=us-east-1
for f in SSH.tar.gz BGL.zip HDFS_v1.zip; do aws s3 cp research/datasets/loghub/raw/$f s3://$B/cost/input/$f; done
aws s3 cp research/datasets/loghub/raw/SSH.tar.gz s3://$B/smoke/input/SSH.tar.gz
for R in us-east-1 eu-west-1 ap-southeast-2 sa-east-1 ap-northeast-1; do
  AWS_REGION=$R aws ec2 get-default-credit-specification --instance-family t4g --query InstanceFamilyCreditSpecification.CpuCredits
  AWS_REGION=$R aws ec2 describe-instances --filters Name=tag:project,Values=vtop-eval \
    Name=instance-state-name,Values=pending,running,stopping,stopped --query 'Reservations[].Instances[].InstanceId'
done
```

The PERF plugin zip (`perf/input/s3sink-12.1.15.zip`) is staged by `perf/launch.sh` from `.tmp/rq4/` if it is
missing.

### D1. Launch commands (unchanged launchers and arguments, as on 2026-11-22)

```bash
export AWS_PROFILE=vtop-op AWS_REGION=us-east-1; L=research/experiments/rq5-cloud/run-ec2.sh
C=research/experiments/rq5-cloud/cost; W=research/experiments/rq5-cloud/wan; O=research/experiments/rq5-cloud/smoke/oracle.py
# COST (t4g.medium)
MAX_MIN=200 $L cost $C/user-data.sh t4g.medium $C/cost.py $O 2>&1 | tee .tmp/v0110-cost.txt &
# TAMPER (t4g.small)
MAX_MIN=90 $L tamper research/experiments/rq5-cloud/tamper/user-data.sh t4g.small \
  research/experiments/rq5-cloud/tamper/tamper.py 2>&1 | tee .tmp/v0110-tamper.txt &
# HDFS re-check (t4g.large)
MAX_MIN=200 $L cost $C/user-data-hdfs-recheck.sh t4g.large $C/cost.py $O 2>&1 | tee .tmp/v0110-hdfs-recheck.txt &
# WAN, four regions (t4g.medium each)
for R in eu-west-1 ap-southeast-2 sa-east-1 ap-northeast-1; do
  AWS_REGION=$R MAX_MIN=170 $L wan $W/user-data.sh t4g.medium $W/wan.py $C/cost.py $O 2>&1 | tee .tmp/v0110-wan-$R.txt &
done
# SCALE (8 x t4g.large: the whole 16-vCPU us-east-1 cap; its launcher refuses while other us-east-1 VMs run)
DRY=1 research/experiments/rq5-cloud/scale/launch.sh
research/experiments/rq5-cloud/scale/launch.sh 2>&1 | tee .tmp/v0110-scale.txt
# PERF, two legs (2 x t4g.large each: broker + sink)
research/experiments/rq5-cloud/perf/launch.sh apse2 2>&1 | tee .tmp/v0110-perf-apse2.txt &
research/experiments/rq5-cloud/perf/launch.sh use1  2>&1 | tee .tmp/v0110-perf-use1.txt &
```

**Schedule.** The binding constraint is the 16-vCPU cap in us-east-1. SCALE needs all 16. The other us-east-1 VMs
together need 10: COST 2, TAMPER 2, HDFS 2, PERF use1 4. On v0.10.4 the run took 5 h 27 min (02:18Z–07:45Z), with
PERF use1 started after SCALE. A shorter order:

1. **T0:** SCALE in us-east-1 (about 45 min on v0.10.4). At the same time, start WAN ×4 and PERF apse2. These run in
   other regions and do not count against the us-east-1 cap.
   - **Check this first:** ap-southeast-2 would then run WAN (2 vCPU) and PERF (4 vCPU) together, which D16 did not
     do.
   - The operator cannot read Service Quotas. If RunInstances is refused there, start PERF apse2 after WAN apse2
     (67 min on v0.10.4).
2. **T0 + about 45 min,** when SCALE has terminated: start COST, TAMPER, HDFS re-check and PERF use1 together
   (10 vCPU).

Expected wall time, from the v0.10.4 durations:

| Leg | v0.10.4 duration |
|---|---|
| SCALE | 44 min |
| COST | 42 min |
| HDFS re-check | 28 min |
| TAMPER | 4 min |
| WAN | 40–67 min |
| PERF apse2 | 2 h 35 min |
| PERF use1 | 3 h 31 min |

That gives about **4 h 20 min** in total, set by SCALE followed by PERF use1. Pipelining should shorten the VTOP
runs. The baselines' runs are unchanged.

**Cost.** The same legs cost **about USD 3.5** on v0.10.4 (D18). This is mostly EC2 t4g.large hours for PERF and
SCALE, plus inter-region transfer for WAN and PERF apse2. Expect USD 3–4 for v0.11.0. It is the same work, and the VTOP
runs may be shorter. D16's budget was USD 5–15 within the USD 50 cap. D18 says to cut benchmark legs (PERF) before
paper legs if the cap is at risk.

**After each leg:** check that `exit.json` has `rc 0` and `data_objects_left 0`, that `vtopctl-version.txt` reads
`vtopctl 0.11.0`, and that `run.json` names the tag commit. Run the leg's analyzer, the same as for v0.10.4 (LOG.md
427ff):

```bash
research/.venv/bin/python $C/analyze.py $C/results/<run_id>
research/.venv/bin/python research/experiments/rq5-cloud/wan/analyze.py ... --out research/experiments/rq5-cloud/wan/results/combined-v0110
python3 -I research/experiments/rq5-cloud/tamper/analyze.py research/experiments/rq5-cloud/tamper/results/<run_id> \
  research/experiments/rq5-cloud/tamper/results/<date>-local-minio-v0110
research/.venv/bin/python research/experiments/rq5-cloud/scale/analyze.py research/experiments/rq5-cloud/scale/results/<session>
research/.venv/bin/python research/experiments/rq5-cloud/perf/analyze.py <use1 dir> <apse2 dir> --out research/experiments/rq5-cloud/perf/results/combined-v0110
```

Each analyzer's exact arguments are in its stage README and in the v0104 `combined-*` folders' `summary.json`
`inputs`. If a PERF run fails on the oracle, apply `perf/rejudge.py` as in `perf/LESSONS.md`. Log every launch,
result and anomaly in `rq5-cloud/LOG.md` as it happens.

### D2. D15 close-out (root, after every leg is pulled and committed)

```bash
export AWS_PROFILE=vtop-eval AWS_REGION=us-east-1; B=vtop-eval-XXXXXXXXXXXX; LB=vtop-eval-lock-XXXXXXXXXXXX; ACC=XXXXXXXXXXXX
for e in cost perf scale tamper wan smoke; do                       # 0 missing before deleting anything
  aws s3 sync --dryrun --size-only s3://$B/$e/results/ research/experiments/rq5-cloud/$e/results/ | grep -c download
done
aws s3 rm --recursive s3://$B/ && aws s3api delete-bucket --bucket $B
aws s3api list-object-versions --bucket $LB --query '{Objects: Versions[].{Key:Key,VersionId:VersionId}}' --output json > /tmp/v.json
aws s3api delete-objects --bucket $LB --bypass-governance-retention --delete file:///tmp/v.json   # governance, 1-day retention
aws s3api delete-bucket --bucket $LB
aws iam detach-role-policy --role-name vtop-eval-ec2 --policy-arn arn:aws:iam::$ACC:policy/vtop-eval-tamper-ec2
aws iam detach-role-policy --role-name vtop-eval-ec2 --policy-arn arn:aws:iam::$ACC:policy/vtop-eval-tamper-ec2-optional
aws iam detach-user-policy --user-name vtop-eval-operator --policy-arn arn:aws:iam::$ACC:policy/vtop-eval-tamper-operator
for p in vtop-eval-tamper-ec2 vtop-eval-tamper-ec2-optional vtop-eval-tamper-operator; do
  aws iam delete-policy --policy-arn arn:aws:iam::$ACC:policy/$p; done
for R in us-east-1 eu-west-1 ap-southeast-2 sa-east-1 ap-northeast-1; do   # sweep: nothing may be left
  AWS_REGION=$R aws ec2 describe-instances --filters Name=tag:project,Values=vtop-eval \
    Name=instance-state-name,Values=pending,running,stopping,stopped --query 'Reservations[].Instances[].InstanceId'
  AWS_REGION=$R aws ec2 describe-volumes --filters Name=status,Values=available --query 'Volumes[].VolumeId'
  AWS_REGION=$R aws ec2 describe-addresses --query 'Addresses[].PublicIp'
done
```

Coordination files go to `<stage>/coord-s3/`, which is git-ignored, before the bucket is deleted. Any kept
`perf/data/<session>/` prefix (a failed run) is copied to `.tmp/` first. Keep the user `vtop-eval-operator`, the role
and instance profile `vtop-eval-ec2`, the budget, and the long-lived #722 CI buckets and role (memory: never delete
them). Do not touch `rscap-eval-*`. Record the close-out and the Cost Explorer figure in the LOG. Cost Explorer lags by
about a day.

## E. Analysis, paper, sync

1. **Fill the set.** In `research/analysis/scripts/analyze.py` `SETS["v0110"]` and in
   `verify_v0110_data.py` (COST, WAN, TD, SD, PD), replace every `PLACEHOLDER-*` with the real result folders.
   Both scripts refuse to run while one is left. Decide the model keys with G3: keep the shared v010 sweeps, or
   point to new v011 sweep files.
2. `research/.venv/bin/python research/analysis/scripts/analyze.py --set v0110` writes `analysis/v0110/`. It asserts
   one engine commit over every `<date>-v0110-*` run.
3. **Verify.** Run `VERIFY_COLLECT=1 research/.venv/bin/python research/analysis/scripts/verify_v0110_data.py`.
   The script is a copy of the v0104 verifier with the paths, build and version switched. Its literal numbers are
   still the v0.10.4 values, so every failing check is a number that moved.
   - Confirm each new value from the run files and update the literal and its label, written as "(v0.10.4: x)".
   - Then run the script without `VERIFY_COLLECT`.
   - Checked on 2026-11-22: with the paths mapped back to v0104, the copy passes all 349 checks (`--skip-repro`).
4. **NUMBERS.** Copy `make_numbers_v0104_core.py` to `make_numbers_v0110_core.py` (inputs `analysis/v0110`) and
   `make_numbers_v0104.py` to `make_numbers_v0110.py` (old column v0.10.4, from `analysis/v0104/NUMBERS-v070.md`).
   Then write `analysis/v0110/NUMBERS-v070.md` and `NUMBERS.md`. Rewrite the "Read first" header for v0.11.0: the
   pipelined path, the overlapped `verify_ms`, and #924.
5. `research/.venv/bin/python research/analysis/scripts/diff_summaries.py research/analysis/v0104/summary.json research/analysis/v0110/summary.json --out research/analysis/v0110/DIFF-v0104.md`
6. `research/.venv/bin/python research/analysis/scripts/make_protocol_figures.py --set v0110`. `--set v0110` was
   added in C43 and packages into `analysis/v0110/package/`. Install the packaged tables and figures into both
   versions, the same as f67706f.
7. **Paper edits** go in both versions (`paper/` 12p and `paper/tnsm-10page/`) and the drafts
   mirrors (`research/drafts/manuscript-tnsm-12p/`, `-10p/`).
   - Numbers and versions: v0.10.4/be5b419 → v0.11.0/<commit> (§III, §IV, §V, §VI, §VII, supplement, rq5_tamper
     tables).
   - The code-citation comments: section B.
   - The protocol text of section F1.5, if G2 says yes.
   - The fault_matrix table (unused, C37).
   - The cover letter, `hypotheses.md` answers, the tamper README and `RESULTS.md`.
   - Never the acknowledgment.
8. **Narrative review.** List every number, version and claim changed in the narrative sections
   (abstract, §I, §VIII, §IX) for review. It must flag the PERF narrative:
   - The "stop-and-wait ... plan to pipeline it" diagnosis is now history, and the gap must be re-measured.
   - The "verification is not the main cause of the gap" claim must be re-checked on v0.11.0 numbers.
   - The memory claim: up to width × `max_bytes` sealed data is now held in flight.
9. **Audit, build, commit, sync.**
   ```bash
   cd paper && latexmk -pdf -interaction=nonstopmode -outdir=build main.tex && cd ..
   (cd paper/tnsm-10page && latexmk -pdf -interaction=nonstopmode -outdir=build main.tex)
   python3 -I <manuscript checker> paper --build
   git add <explicit paths>; git commit -m "..."      # plain message, no AI attribution
   git push origin main                               # the post-commit hook also pushes when SKIP_SYNC is unset
   scripts/sync-overleaf.sh status && scripts/sync-overleaf.sh push
   ```
   Page limits: 12p ≤ 12 and 10p ≤ 10. Expect pressure from the Algorithm 1 rewrite.
10. Write a HANDOFF entry, set the BOARD rows, then do the artifact v1.2.0 (D18, after the paper).

## F. v0.11.0 changes that touch the harnesses, the oracle or the paper

### F1. Pipelining (#892 = #895 merged into it, at e0fa7772; fix #924 open)

**F1.1 What changed in code** (engine.rs at 08e072a0):
- `run_cycle` :4235 spawns one task per sealed window (`process_until_verified`). Each task holds one of `width`
  upload slots shared across cycles (`acquire_upload_slot`). Reading continues while batches are on the wire.
- Backpressure (`inflight_is_full`): reading stops while sealed batches hold `width × max_bytes`, or number
  `2 × width`.
- `settle_inflight` :4877 acts on a per-source-type `VecDeque` in seal order. The order of operations:
  1. Finished tasks are joined first, giving one consistent snapshot per settlement.
  2. Every failure anywhere in the queue is handed back. Later queue entries of the same unit and content generation
     are marked `superseded`, and the rewind goes to the lowest failed start per unit (`lowest_rewind_per_unit`
     :7295, as #891).
  3. Commits are taken **from the front only**, and only for an entry whose own result is VERIFIED.
  4. A superseded entry that verifies is held (`Unsettled::held_in_process` :7230) until the adapter is committed
     through its end. A superseded entry that fails rewinds nothing.
- The object check now runs as its own task as soon as OBJECT_UPLOADED is recorded, overlapping the manifest write.
  VERIFIED is written only after both checks pass. `verify_ms` counts the whole overlapped check.
- The ledger handle became `Arc<dyn StateStore>`. Ledger schema, states and `can_transition` are unchanged:
  `vtop-state` and `state_machine.rs` have test-only diffs since v0.10.4.

**F1.2 Answers to the coordinator's questions:**
- **(a) Commit order per source unit is still strictly read order.** `SOURCE_COMMITTED` is written only by
  `commit_verified` (:2598, adapter call :2656). That happens from the queue front, in the single settle loop, after
  every earlier-sealed window of the source type has settled. Across units of one source type there is now
  head-of-line blocking, which is a liveness cost and not a safety one.
- **(b) Ledger states and transitions are unchanged.** What changed is concurrency and timing:
  - Several rows of one unit are routinely between BATCHING and VERIFIED at once. Before, that happened only after
    rotation, a size-limited read or a rebuilt window.
  - VERIFIED rows wait behind an earlier in-flight row.
  - The object check overlaps the manifest PUT.
  - At 08e072a0, BATCHING rows were inserted by the tasks, so **out of seal order**. That is the defect #924 fixes.
- **(c) The source checkpoint cannot pass a batch still in flight in the running engine** (front-only commits). The
  **read head** can now be up to `width × max_bytes` ahead of the oldest unsettled batch, across passes. A failure is
  handed back at the end of the pass in which its task is seen finished, so after several further reads. Before, it
  was handed back in the same cycle with no intervening read.
- **After a crash, at 08e072a0, the checkpoint could pass unrecorded data.** That is the #924 bug, which we reproduced
  (F1.4). Recovery rewinds a REPLAY_REQUIRED row to its start. The file adapter sets
  `read_byte = max(start, committed_byte)` (file_source.rs `replay_from_marker`, :4180ff, unchanged since v0.10.4), so
  a row whose start is **above** the committed end moves the head **forward**, past a range no row records.

**F1.3 What #924 enforces, and whether the paper and model already state it:**
- **The invariant (#924, commit 260401d2,** `Pipeline::record_queued`**):** each sealed window's BATCHING row is
  written in seal order, before its task is spawned and so before it can take an upload slot. The row is fsynced at
  the latest by the next synchronous=FULL write (VERIFIED or SOURCE_COMMITTED). Because the SQLite WAL is a prefix
  log, any durable row of a later window implies durable rows for every earlier window of the source type. Stated
  for the paper:

  > *For every unit u, the ledger rows of u, ordered by read order, cover a contiguous run of ranges starting at or
  > below C(u); no row of u is durable unless the rows of every range of u read before it are durable.*

  Recovery's "rewind to the lowest uncommitted start and hold VERIFIED rows above it" (#552/#624/#639) is safe only
  under this invariant. A refused insert becomes a pre-VERIFIED failure with no task, and its range is handed back.
- **The paper does not state it.**
  - Algorithm 1, line 2 says "persist its range in BATCHING" inside the concurrent FORALL, with no order.
  - §V's proof sketch (supplement step (iii): "Every cycle's first read of u starts at or below F(u) …") argues
    within a cycle, and its restart case assumes recovery's rewind lands at or below C(u). That holds only when no
    later row is durable without the earlier ones.
  - The engine before pipelining kept the invariant implicitly: about one window per unit per cycle, with rows
    inserted in the cycle.
  - **Add it** as an implementation obligation in §IV-C (one sentence: rows are recorded in read order before any
    batch of the cycle is uploaded). Use it in the restart case of the proof sketch.
- **The bounded model assumes it without saying so.**
  - `vtop_model.py` `read_seal` (:308-318) creates every row of the cycle, as SEALED, in one atomic step and in read
    order. `crash+ledger_tail_loss` (:280-286) undoes only the last unsynced write. So a durable later row with no row
    for an earlier range cannot occur in the model, and the model could not have found this bug.
  - The model is also cycle-atomic: no read happens while `cycle` is set (:308-318), so it does not cover reads
    interleaved with in-flight batches, or failures settled passes later.
  - For a v011 variant, add three things:
    1. A seal-order queue with commits from the front.
    2. Reads allowed while the queue is non-empty, bounded by a width.
    3. Failure handling at any queue position, with `superseded` marking.
  - As an ablation, add row insertion by tasks, which should reproduce the 08e072a0 counterexample.
  - Until then, §V must say the model checks the v0.10.4 cycle (B batches per unit and cycle), and that the
    pipelined path relies on #924's ordering. This is gate G3.
- **Residual to raise with the maintainers (not tested).** In `record_queued`'s error branch (PR #924 head,
  `continue` after pushing a failed entry), later windows of the same unit are still recorded and spawned in the
  same pass. If A's insert is refused, B's row can be written and B can become VERIFIED. A crash before the next
  settlement then leaves B with no row for A, which is the same shape as the original bug. It needs a ledger write
  failure plus a crash in one pass.
  - Defence in depth: recovery should lower a unit's rewind to C(u) when no row starts at C(u), or refuse a forward
    jump. A cheap engine-side fix: stop recording later windows of a unit after its insert is refused.

**F1.4 Would the RQ1 oracle catch this bug? Yes. It did.**
- Our 2026-11-22 smoke ran `exp_crash.py`, 1 trial × 3 kills per scenario, against a vtopctl built from main
  08e072a0. The power-loss trial reported `unsafe_commits_at_crash 2`, `unsafe_commits_final 1`,
  `complete False` and `lost_bytes 56,640,517`.
- Evidence is in `.tmp/v0110-prerelease-finding/smoke-main-08e072a0/crash/raw/power-loss-t00` (ledger, WAL and four
  engine logs; git-ignored, kept).
- **Mechanism, from the logs:**
  - Life 0 sealed ssh.log windows [12,582,751, 16,776,990), [16,776,990, 20,971,191) and
    [20,971,191, 25,165,417).
  - The third window's task wrote its row and uploaded its object (OBJECT_UPLOADED) while the second window's task had
    not started. The kill landed then. The power cut after life 0 dropped 0 WAL commits, so this is a plain SIGKILL
    effect.
  - Life 1 recovery:
    1. Committed [.., 16,776,990) (RetrySourceCommit).
    2. Marked the third window's row REPLAY_REQUIRED, and logged `file source rewound for replay read_byte
       20971191`, which is above the committed 16,776,990.
    3. Re-read and committed [20,971,191, 25,165,417) as a rebuild of the recorded window.
  - [16,776,990, 20,971,191) was never archived (4.19 MB of ssh.log). Later lives lost more. The ledger shows
    committed rows on both sides of the hole.
- **The oracle caught it** because it judges the archive and the committed point against the source. It does not
  trust the ledger:
  - `unsafe` means committed but not archived.
  - `lost_bytes` means missing from the archive after the drain.
- **Detection is probabilistic.** A re-run of 4 + 4 trials × 4 kills on main did not hit it again, and 8 trials on
  v0.10.4 did not either. The window is a later task winning the slot race before an earlier one writes its row. The
  full campaign (40 trials × 8 kills) has a fair chance of hitting it, but no guarantee.
- **What is missing from the oracle:** nothing for detection. For diagnosis, two additions are useful and cheap:
  - A per-kill **ledger-contiguity check:** for every unit, the durable rows ordered by start must tile
    [C(u), max end) without a hole. A hole is the precondition of this bug and is visible at every kill, even when the
    drain later happens to cover it.
  - Recording the recovery rewind targets from the engine log.
  - Neither is added yet, because they would change the trial record format. Proposed for the v0110 campaign as
    an extra field. They are read-only and do not change any existing field.

**F1.4b The #924 head as of 2026-11-22 is not yet a working fix.** See gate G1b: the batch-id mismatch leaves every
batch at "not found", so nothing commits. This is a liveness break, not a safety one: no unsafe commit was observed.
It needs a fix before the tag.

**F1.5 Paper text that changes with pipelining** (both versions unless noted):
- **§IV-C, Algorithm 1** (12p `sections/04_protocol.tex:124-163`; 10p `04_protocol.tex:107-117` and supplement
  Algorithm S2, `supplemental.tex:358-390`):
  - These say "the cycle awaits every result and then commits serially in read order", "await all; sort the results
    by read order", "two batches of one unit can share a cycle after a rotation …".
  - New wording: a seal-order queue; commits from the front as batches settle; failures handed back at the next
    settlement; later same-unit windows superseded (held if VERIFIED); rows recorded in read order before upload
    (#924); a backpressure bound.
- **§V** (12p `05_correctness.tex:59-60, 89-90, 112, 129, 140, 158-159, 180`; 10p 52-53, 82-83, 104, 123, 141-142,
  163):
  - "Within a cycle …" and "B batches of the unit per cycle" are cycle-based.
  - Either restate the property per seal-order queue, or scope the model to the v0.10.4 cycle (G3).
  - The proof sketch is supplement steps (i)–(iii), `supplemental.tex:256-307`, with code citations :4278/:4288 that
    no longer exist.
- **§III** `03_system_model.tex:230` (10p :203): "range of its unit failed in the same cycle".
- **Assumption (replay):** a range must stay re-readable until its batch settles. That can now be up to
  `width × max_bytes` of reads later, not one cycle. File rotation or Kafka retention during that window turns into a
  refused replay (`count_refused_replay`).
- **§I** `01_introduction.tex:80`, **§VIII** `08_discussion.tex:24` and **§IX** `09_conclusion.tex:16`: "per cycle"
  in the model claims. These are narrative text, so list them for review.
- **§VII-E PERF** 12p `07_experiments.tex:268-292`; 10p 270-273; supplement 12p :769-771, 10p :969-971:
  - The maintainers' stop-and-wait diagnosis and "plan to pipeline it" are now the v0.10.4 explanation. The v0.11.0
    numbers replace them.
  - The engine bench (`perf/LESSONS.md`, 2026-11-21) becomes citable as #892's measurement, but it is the
    maintainers' measurement, not ours.
  - The supplement's `max_concurrent_batches 8` (:746) now means width across cycles.
- **Supplement Fig. S2** (per-stage stacked bars, `analyze.py` :468-500): `verify_ms` now overlaps
  `manifest_upload_ms`, so stacking overstates the per-batch time. Note it in the caption, or draw verify beside the
  manifest PUT. On localfs both are a few ms. On S3 (COST/WAN per-stage tables) the overlap is a full round trip.
- **Fig. 2 (lifecycle):** states and transitions are unchanged, so the figure stands. Its source comment cites the
  v0.7.0 hold-back lines. Check the caption for "cycle" wording.

### F2. Other changes since v0.10.4 (32 commits on main 08e072a0; 4 harness-relevant PRs still open)

| Change | Harness file affected | Status / fix |
|---|---|---|
| `--json` object reports carry `report_version` (#847) | `smoke.py`, `cost.py`, `wan.py`, `scale.py`, `perf.py`, `tamper.py` read scrub, audit-coverage, audit verify, validate | Additive key. `process-once`, `list-batches`, `status` and `validate --print-effective` are not stamped (`report.rs` NOT_STAMPED). Smoke: `exp_cost.py` (process-once JSON) and `exp_tamper.py` ran clean on 08e072a0. No fix needed. |
| `vtop_sealed_batches_in_flight` gauge (#892). Metric names otherwise unchanged (new snapshot `docs/surface/metrics-engine.txt`) | `perf.py`/`scale.py` scrape logs, not new metrics | Optional: record the gauge in PERF. No fix needed. |
| `max_concurrent_batches` is now width across cycles. Memory up to width × `max_bytes` sealed data (8 × 16 MiB in COST/WAN/PERF/SCALE, 4 × 1 MiB in TAMPER) | RQ3/RQ5 configs unchanged | No fix needed. Report memory as measured, never as the setting. |
| `verify_ms` overlaps `manifest_upload_ms` (#892) | `exp_cost.py` STAGES, `analyze.py` stage figure, cost/wan per-stage summaries | Analysis and caption note (F1.5). Raw data are unchanged. |
| Log strings the harnesses match (`batch failed`, `recovered: REPLAY_REQUIRED`, the three `LOG_EXPECT` verification lines, `batch_metrics`, `stale VERIFIED`, `storage re-check failed`, …) | `wan.py` KEY_MESSAGES, `cost.py`/`perf.py` LOG_EXPECT, `exp_tamper.py`, `tamper.py` | Each occurs the same number of times at v0.10.4 and 08e072a0 (`git grep -c`). No fix needed. |
| Kafka source warns about a plaintext link to a non-loopback bootstrap on every start (#863) | PERF (broker on another host): one WARN line per start. Local RQ1 Kafka and RQ4 use localhost (no warning) | Harmless. `perf.py` counts only `verification_failed` and `event`s. |
| TLS private-key permission refusal (#863) | vtop-node only (`SecretFileKind::TlsPrivateKey`). The harnesses use no TLS keys | None. |
| Group commit (#832), Helm admin auth (#864), metadata feature level 9 (#852), listener caps (#862), gateway failover (#831), tier copy (#868), PostgreSQL in the container image (#867) | none (cluster plane, node, Helm, container) | None. |
| Spool marker records the earliest/latest line time (#865) | `exp_crash.py` spool-mix: the oracle uses byte ranges only | None. The spool smoke passed. |
| #827 per-file and per-directory fsync | unchanged since v0.10.3 | RQ3 local cost stays fsync-bound (as v0.10.4). |
| **Open on 2026-11-22: #866** (SQLite one-way steps only via `vtopctl migrate`) | Every harness creates a fresh ledger per trial or run. A new ledger is created at the newest version on open, and the step list is empty in the PR | No effect as written. Only `power_loss_truncate`, the tamper `UPDATE … SET state='verified'` and `exp_norecheck` touch ledgers, all of the same build. Do **not** open a v0.10.4 ledger with v0.11.0 if a step lands (it would be refused). |
| **Open: #896** (no forced Kafka re-assign, no idle sleep after one empty pass) | RQ1 Kafka drain times, PERF throughput | Timing only. Re-check F5 stalls in `exp_kafka.py` if it lands. |
| **Open: #762** (gateway gzip/zstd produce) | none: the vtop-kafka gateway, not the Kafka source | None. |
| **Open: #924** (ledger row in seal order) | RQ1 safety | Gate G1. |

Smoke results on 08e072a0 (2026-11-22, scratch output; evidence in `.tmp/v0110-prerelease-finding/`):

| Harness | Run | Result |
|---|---|---|
| `exp_crash.py` | file-mix, spool-mix, power-loss, 1 trial × 3 kills | file-mix and spool-mix pass. Power-loss failed as in F1.4 |
| `exp_crash.py` re-run | file-mix and power-loss, 4 trials × 4 kills each | Pass |
| `exp_tamper.py` | ssh, 1 rep, 27 trials | Every mutation detected except the expected acceptances (M0 unmutated, size-only M1 same-size flip) |
| `exp_cost.py` | process-once ssh + bgl batch sweep, and run mode ssh | Ran clean. JSON parsing unaffected |
| `rq5-cloud/tamper/tamper.py` | local MinIO, all 55 cases | Every verdict equals the 20261122-local-minio-v0104 run, including the known VER-SUSPEND-RUNNING difference (1 write, #883). This exercises the `--json` scrub, verify and audit parsing |
| PR #924 head 260401d2 | crash smoke | 0 commits ("not found: batch"), stopped (G1b) |
| `exp_kafka.py` / RQ4 | — | Not run: rq4-kafka held port 9092 |
| Other AWS drivers (cost, wan, scale, perf) | — | Not run: they need S3 |

With `--set v0104` re-run into scratch, analyze.py is byte-identical to `analysis/v0104/` after the C43 SETS change.

## G. Summary for tag time

- **Wall time:**
  - Local: about 50 min of work in parallel groups, plus quiet-host waits (which reached 1 h 42 min on
    2026-11-22), plus about 7 min for three local tamper runs.
  - AWS: about 4 h 20 min with the order in D1. It was 5 h 27 min on v0.10.4.
  - Analysis and paper: 3–4 h. That is the D16 time from data to commit, plus the protocol rewrite if G2 says yes.
  - Local and AWS run side by side, so tag → synced paper is about 8–9 h if nothing fails.
- **Cost:** about USD 3.5 (the v0.10.4 figure). Budget D16: USD 5–15 within the USD 50 cap.
- **Decisions needed at the tag:** G1 (#924 in the tag), G2 (protocol text change: yes or no), G3 (extend the model or
  scope it), the AWS "go", the ap-southeast-2 concurrency in D1, and whether to add the ledger-contiguity oracle field
  (F1.4).

## Note 2026-11-23: #927 (read-back checksum mismatch → failed verification) is in v0.11.0

From the vtop-engine maintainers: #927 merged to main at 2026-11-22 21:29 UTC and ships in v0.11.0 (earlier mislabelled as v0.11.1).
When a store returns bytes that fail its own `x-amz-checksum-*` during the verification read-back (BLAKE3 read-back,
SHA-256 read-back of a multipart object), v0.10.x surfaced a streaming I/O error: the batch was not marked FAILED, its
rows stayed in flight until a restart, `vtop_verification_failures_total` did not count it. On v0.11.0 it is a failed
verification: the batch is marked FAILED, counted and alerted. Commit safety is unchanged in both (never committed).
Code `crates/vtop-upload/src/s3_native.rs`, tests `crates/vtop-upload/tests/readback_checksum.rs`.

Impact on the re-pin: clean runs (throughput, crash safety, verify-manifest) are unaffected. Tamper / storage-fault
cells that serve altered bytes (RQ2 tamper on MinIO/S3, the E-RQ5 storage-fault trials) may now show FAILED rows and
counter increments where v0.10.4 showed a stuck in-flight batch. The analysis and the RQ2/RQ5 text must expect and
report that difference (as a behaviour change of the engine, not a harness change). v0.11.1 (≈ Dec 4) holds only
cluster/replication and security work; nothing on the single-engine archival path, so the paper re-pins to v0.11.0.
