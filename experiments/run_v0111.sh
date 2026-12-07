#!/usr/bin/env bash
# Re-runs every binary-dependent local experiment on vtop-engine v0.11.1, decision D18 (C48: v0.11.1 = v0.11.0 + #932,
# supersedes v0.11.0 as the paper's build; copy of run_v0110.sh, whose 20261123-v0110-* folders stay as a replication;
# same parameters as the
# v0.10.4 campaign run_v0104.sh, D16). PREPARED BEFORE THE TAG (C43): repin.sh --apply sets D and ENGINE_COMMIT.
# Results go to new <D>-* folders; v0.7.0, v0.10.2 and v0.10.4 results stay archived and are not overwritten.
# Progress goes to experiments/campaign-v0111.txt (*.log is git-ignored).
#
#   research/experiments/run_v0111.sh            # sequential, as run_v0104.sh (about 1 h of work + quiet-host waits)
#   PARALLEL=1 research/experiments/run_v0111.sh # correctness groups in parallel (REPIN-v0110.md step C), timing alone
#
# Group A (local files only): RQ1 crash, then RQ2 tamper and the no-recheck ablation. Group B (Kafka on port 9092,
# so never two at once): RQ1 Kafka, then RQ4 VTOP side. Timing (RQ3) always runs last and alone on a quiet host.
set -u
quiet() {  # timing runs wait for a quiet host (1-min load < 4 on 18 cores), at most 2 h; the load is recorded
  for _ in $(seq 1 120); do l=$(sysctl -n vm.loadavg | awk '{print $2}'); awk -v l="$l" 'BEGIN{exit !(l<4)}' && break; sleep 60; done
  echo "-- host load before timing step: $(sysctl -n vm.loadavg) at $(date)"
}
cd "$(dirname "$0")/.." || exit 1
export VTOP_BUILD=v0.11.1
PY=.venv/bin/python
R=experiments
D=20261123-v0111
ENGINE_COMMIT=a7b4491
V=../.tmp/vtop-engine-v0.11.1-dl/vtop-engine-0.11.1-aarch64-apple-darwin/vtopctl
case "$ENGINE_COMMIT" in PLACEHOLDER*) echo "run repin.sh --apply first (ENGINE_COMMIT not set)" >&2; exit 1 ;; esac
"$V" --version | grep -q "^vtopctl 0\.11\.1$" || { echo "$V is not vtopctl 0.11.1" >&2; exit 1; }
[ -x ../.tmp/vtop-engine-norecheck-v0.11.1/target/release/vtopctl ] \
  || { echo "build the ablation first: research/experiments/rq2-corruption-recovery/build_norecheck.sh v0.11.1" >&2; exit 1; }
echo "== vtopctl $($V --version) ($ENGINE_COMMIT, release archive, SHA256SUMS + cosign checked) $(date)"

group_a() {
  echo "== RQ1 crash campaign (power loss: WAL truncated to the last fsynced commit) $(date)"
  echo "-- load $(sysctl -n vm.loadavg)"; $PY $R/rq1-source-safety/code/exp_crash.py --out $R/rq1-source-safety/results/$D-crash --trials 10 --kills 8
  echo "== RQ2 tampering $(date)"
  echo "-- load $(sysctl -n vm.loadavg)"; $PY $R/rq2-corruption-recovery/code/exp_tamper.py --out $R/rq2-corruption-recovery/results/$D-tamper --datasets ssh,linux --reps 2
  echo "== RQ2 V-norecheck ablation (build_norecheck.sh v0.11.1) $(date)"
  echo "-- load $(sysctl -n vm.loadavg)"; $PY $R/rq2-corruption-recovery/code/exp_norecheck.py --out $R/rq2-corruption-recovery/results/$D-norecheck --datasets ssh,linux --reps 2
}
group_b() {
  echo "== RQ1 Kafka campaign $(date)"
  echo "-- load $(sysctl -n vm.loadavg)"; $PY $R/rq1-source-safety/code/exp_kafka.py --out $R/rq1-source-safety/results/$D-kafka
  echo "== RQ4 VTOP side (the three sinks are unchanged and not re-run) $(date)"
  echo "-- load $(sysctl -n vm.loadavg)"; $PY $R/rq4-baselines/code/exp_baseline.py --out $R/rq4-baselines/results/$D-rq4 --systems vtop --cells ssh-p1:corrupt:10,ssh-p1:lost:10,hdfs-p4:kill:5
}
echo "-- order: correctness first, timing last (RQ3 waits for a quiet host)"
if [ "${PARALLEL:-0}" = 1 ]; then
  group_a > experiments/campaign-v0111-groupA.txt 2>&1 & A=$!
  group_b > experiments/campaign-v0111-groupB.txt 2>&1 & B=$!
  wait $A; echo "== group A done $(date) (experiments/campaign-v0111-groupA.txt)"
  wait $B; echo "== group B done $(date) (experiments/campaign-v0111-groupB.txt)"
else
  group_a; group_b
fi
echo "== RQ3 throughput, variants $(date)"
quiet; $PY $R/rq3-cost-ablation/code/exp_cost.py --mode run --out $R/rq3-cost-ablation/results/$D-cost-run --datasets ssh,bgl,hdfs --reps 10
echo "== RQ3 throughput, batch sweep $(date)"
quiet; $PY $R/rq3-cost-ablation/code/exp_cost.py --mode run --batch-sweep --out $R/rq3-cost-ablation/results/$D-cost-run --datasets bgl,hdfs --reps 5
echo "== RQ3 per-stage cost $(date)"
quiet; $PY $R/rq3-cost-ablation/code/exp_cost.py --out $R/rq3-cost-ablation/results/$D-cost
echo "== done $(date)"
