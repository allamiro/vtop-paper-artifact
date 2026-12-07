# Engine benchmark round on one EC2 host (vtop-engine v0.11.1, 2026-11-23/24)

The files in this folder are copies of run files from the vtop-engine project's own benchmark round on one
EC2 `c6i.4xlarge` (instance `i-08a7a2b18ee9964d0`, `us-east-1a`, AMI `ami-0a951420c495183dc`, kernel
`7.0.0-1018-aws`, Docker 29.10.0; data volume 150 GiB gp3, 3000 IOPS, 125 MiB/s, encrypted). These runs used the
engine repository's harnesses (`benchmarks/archive_compare`, `benchmarks/link_compare`, `benchmarks/spool_compare`,
the `nocomp` driver), not
this study's harness and oracle. The full round was judged in the author's close-answers sheet
(`vtop-v0111-close-answers.md`, 2026-11-24, kept outside the repo). Hypotheses and answers:
`research/hypotheses.md` H4.4, H3.8, H3.9 and H4.5 (#748, added 2026-11-24). Numbers are checked by `research/analysis/scripts/verify_c6i_round.py`.

## Tarballs (fetched from the round's S3 results bucket, kept in the git-ignored `.tmp/v011-aws/`)

| Folder here | Tarball | sha256 (matched at fetch and again on 2026-11-24) | Path inside |
|---|---|---|---|
| `746-store-kills/` | `746-store-kills.tar.gz` | `f5a20e46636b9b4a9a218e49963291cd3d76d9815dd03e7d36d040a8c8e13649` | `746-store-kills/results/archive-store-kills-v0111/{archive.csv,kills.csv,environment.json}`, `746-store-kills/env/host.env`, `746-store-kills/phase.log` |
| `746-time-kills-fault/` | `746-time-kills-fault.tar.gz` | `9e74e2a9923c2f598e923a34596a6fb971554d7ce52e5059fca0e0df6910b1d5` | `746-time-kills-fault/results/archive-time-kills-fault-v0111/{archive.csv,kills.csv,environment.json}`, `.../env/host.env`, `.../phase.log` |
| `747/` | `747.tar.gz` | `d7ad974c3ab0b802e43694d9591d51bf75a337d25c9543e3b09fb57f46be74de` | `747/results/link-hosted-v0111/{link.csv,environment.json}`, `747/env/host.env`, `747/phase.log` |
| `748/` | `748.tar.gz` (1.5 GB) | `d58a845d837d500e384bbc2cceabd1a41d175ab2d705334feadd7b6e88cd1ac4` | `748/results/spool-hosted-{crash,rotation}-v0111/{spool.csv,kills.csv,environment.json}`, `748/env/host.env`, `748/phase.log`; `748/evidence/` (below) |
| `nocomp/` | `nocomp.tar.gz` | `5eadd0ade6c0d64444a0ac4ceeae9f3da78b7e94ecdcd9d1938de9cdd8e1bd31` | `nocomp/results/nocomp-20261124T054235Z/{summary.txt,results.jsonl,environment.json,build.txt}`, `nocomp/env/host.env`, `nocomp/phase.log` |

The `phase.log` copies sit beside the other files locally but are not in git (the repo ignores `*.log`); they stay
in the tarballs. The lines this folder relies on: #746 and #747 "step run: exit 0" and "step check: exit 0"; for #748
(two plans, no other step) "step hosted-crash: exit 0", "40 of 40 expected rows present", "step
check-hosted-crash: exit 0", "step hosted-rotation: exit 0", "52 of 52 expected rows present", "step
check-hosted-rotation: exit 0", and the run commands with `--host-class dedicated`;
nocomp "/var/lib/vtop-bench/tmp/nocomp-cache/BGL.zip: OK" and ".../bgl/bgl.log: OK" (the pinned SHA-256s in the
bench script).

### #748 evidence files (`748/evidence/`)

Copied from `748/results/<run>/logs/<key>/` in the tarball, renamed `<key>.<file>`; the two `vtop.log` files are
stored as `.vtop-log.txt` because the repo ignores `*.log` (contents byte-identical; sha256 below). Not copied: the
other per-run logs and the bucket snapshots (1.4 GB).

| File here | sha256 |
|---|---|
| `vtop-strong-crash-K2-1-file-rename.tap.csv` | `fdeed6e3bcb1e2d7072394c15c8c253a02df0988ae09e1a10059a3a07426576d` |
| `vtop-strong-crash-K1-2-file-rename.tap.csv` | `00b494337904c28552bf8a850de1db454347188dd960786f805f9eb32a1e7715` |
| `vtop-strong-down-while-rotating-1-file-rename.generator-state.json` | `c998854ade66f70bc09755ef2df90697cde5f020ba15f159b68ea7471bb139c0` |
| `vtop-strong-down-while-rotating-1-file-rename.vtop-log.txt` | `643d7a97bad36d841daa2576d085f732e9b5d28bcf230a96b872172504a9dbcb` |
| `vtop-strong-down-while-rotating-1-file-copytruncate.generator-state.json` | `b5e1a76018936e6a2556e4bc3eb9fcfe2c1d51a6b4ceb4d1b532808100e3ed42` |
| `vtop-strong-down-while-rotating-1-file-copytruncate.vtop-log.txt` | `985aa33db3cc49199e83da3879dee650335471a6bbf9876b072ee392cacde549` |

They show (a) the tap counting VTOP's bucket-creation request `PUT /bench/` (status 409) as `put_n` 1, so a K2
trigger with N = 1 never fires and a K1 trigger with N = 1 kills VTOP at that request; (b) the 2,031 duplicate lines
of every down-while-rotating run: `app.log` committed at `b0-408231`, then archived again as `app.log.4` after the
rotation while VTOP was stopped.

## Engine build

Every `host.env`: `engine_ref=v0.11.1`, `engine_sha=a7b4491e5b605551554c13a02978fd6319612b25`,
`engine_tree_crates=14e8a13eba59b9225adad3a0c7658a5c267c990e`.

- #746 ran from the `harness` checkout at `14edf8bc` (the tag plus `benchmarks/kafka_compare/crash.py` from
  `d1f55820`, harness only; `benchmarks/archive_compare` is the tag's). Its rows carry `14edf8bc` in `vtop_commit`
  and VTOP's `system_version`; the VTOP image `sha256:c68898cc...` is the same image id as the pristine-tag #747 run
  (`vtop_commit` a7b4491e), so the engine is the tag's.
- #748 ran from the pristine tag checkout (`checkout=pristine`, `harness_commit` = the tag); its rows carry
  `vtop_commit` a7b4491e and `vtop_engine_tree` `a2d397e542cc` (the archive/link harness form, as #746/#747), VTOP
  image `sha256:c68898cc...` as above. Both plans ran with `--host-class dedicated` (rows say `dedicated`; tools 2 CPUs,
  2 GiB), not the hosted label and 1 CPU of the plans' comment. Its `environment.json` has no `host_metadata`; the
  instance type is in `host.env`.
- #747 and nocomp ran from the pristine tag checkout. nocomp used the published Linux release archives of 0.11.0
  and 0.11.1, each checked against its release `SHA256SUMS` (`build.txt`), and the Loghub BGL file checked against
  its pinned SHA-256 (`phase.log`).

## Not copied, not used in the paper

Issues #596 (produce/consume throughput and latency against Kafka), #597 (failover under load), #599 (crash of the whole
replica set; re-run pending) and s29 (#923 scenario 29) measure the engine's Kafka-compatible replicated log, which
the paper's research scope (§8, claim boundaries) puts out of the
paper's claims. #746 `verify-fault` is copied with its run but not used:
no tool read a selected object back, so the tap flipped no byte and the cell exercised no tool's verification.
