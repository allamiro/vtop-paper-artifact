#!/usr/bin/env bash
# Rewrite every vtop-engine pin of the paper's harnesses for a new release, in one go (decision D18; C43).
# DRY RUN BY DEFAULT: prints a unified diff of every change and writes nothing. --apply writes the files.
#
#   research/experiments/repin.sh --tag v0.11.0 --commit <40-hex tag commit> \
#       --gnu-sha256 <aarch64-unknown-linux-gnu tarball digest> --darwin-sha256 <aarch64-apple-darwin tarball digest> \
#       --sums-sha256 <digest of SHA256SUMS itself> [--date YYYYMMDD] [--dl DIR] [--set v0110|v0111] [--apply]
#
# --set (default v0110) names the analysis set whose runner, verifier and analyze.py date it rewrites:
# run_<set>.sh, verify_<set>_data.py, V<SET>_DATE. v0111 (C48, 2026-11-23) is the v0.11.1 copy of v0110.
#
# Run it only after REPIN-v0110.md step A (release verified: SHA256SUMS, both tarballs, cosign). With --dl (default
# .tmp/vtop-engine-<tag>-dl) the digests given are cross-checked against the downloaded SHA256SUMS and files, so a
# typo cannot reach a VM. What it rewrites (REPIN-v0110.md step B lists every line):
#   * the seven rq5-cloud user-data*.sh pins (VTOP_VERSION, VTOP_COMMIT, TARBALL_SHA256 and their comments);
#   * research/experiments/lib/vtoplab.py BUILDS: adds the new build (macOS release binary) after the last entry;
#   * research/experiments/run_v0110.sh: the campaign date and the engine commit in its banner;
#   * research/analysis/scripts/analyze.py and verify_v0110_data.py: V0110_DATE, and BUILD in the verifier.
# It does not touch results, the papers, the artifact, smoke/user-data.sh (archived v0.10.1 smoke) or the cloud
# result-folder PLACEHOLDERs (those names exist only after the VMs ran; REPIN-v0110.md step E1).
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

TAG="" COMMIT="" GNU="" DARWIN="" SUMS="" DATE="" DL="" APPLY=0 SET=v0110
while [ $# -gt 0 ]; do
  case "$1" in
    --tag) TAG=$2; shift 2 ;;
    --commit) COMMIT=$2; shift 2 ;;
    --gnu-sha256) GNU=$2; shift 2 ;;
    --darwin-sha256) DARWIN=$2; shift 2 ;;
    --sums-sha256) SUMS=$2; shift 2 ;;
    --date) DATE=$2; shift 2 ;;
    --dl) DL=$2; shift 2 ;;
    --set) SET=$2; shift 2 ;;
    --apply) APPLY=1; shift ;;
    -h|--help) sed -n 2,20p "$0"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done
[[ $TAG =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "--tag vX.Y.Z required" >&2; exit 2; }
[[ $COMMIT =~ ^[0-9a-f]{40}$ ]] || { echo "--commit must be the 40-hex tag commit" >&2; exit 2; }
for v in GNU DARWIN SUMS; do [[ ${!v} =~ ^[0-9a-f]{64}$ ]] || { echo "--$(tr '[:upper:]' '[:lower:]' <<<"$v")-sha256 must be 64 hex" >&2; exit 2; }; done
[[ $SET =~ ^v0[0-9]{3}$ ]] && [ -f "research/experiments/run_$SET.sh" ] || { echo "--set: no research/experiments/run_$SET.sh" >&2; exit 2; }
DATE=${DATE:-$(date -u +%Y%m%d)}
[[ $DATE =~ ^20[0-9]{6}$ ]] || { echo "--date YYYYMMDD" >&2; exit 2; }
VER=${TAG#v}
DL=${DL:-.tmp/vtop-engine-$TAG-dl}

# Cross-check the digests against the verified download, when it is there.
if [ -d "$DL" ]; then
  [ "$(shasum -a 256 "$DL/SHA256SUMS" | cut -d' ' -f1)" = "$SUMS" ] || { echo "SHA256SUMS digest differs from --sums-sha256" >&2; exit 1; }
  grep -q "^$GNU  \./vtop-engine-$VER-aarch64-unknown-linux-gnu.tar.gz$" "$DL/SHA256SUMS" || { echo "gnu digest not in SHA256SUMS" >&2; exit 1; }
  grep -q "^$DARWIN  \./vtop-engine-$VER-aarch64-apple-darwin.tar.gz$" "$DL/SHA256SUMS" || { echo "darwin digest not in SHA256SUMS" >&2; exit 1; }
  for t in aarch64-unknown-linux-gnu aarch64-apple-darwin; do
    f="$DL/vtop-engine-$VER-$t.tar.gz"
    [ -f "$f" ] && { [ "$(shasum -a 256 "$f" | cut -d' ' -f1)" = "$(grep "vtop-engine-$VER-$t.tar.gz$" "$DL/SHA256SUMS" | cut -d' ' -f1)" ] || { echo "$f does not match SHA256SUMS" >&2; exit 1; }; }
  done
  echo "ok: digests match $DL/SHA256SUMS"
else
  echo "note: $DL not found; digests NOT cross-checked (run REPIN-v0110.md step A first)" >&2
fi

python3 -I - "$TAG" "$COMMIT" "$GNU" "$DARWIN" "$SUMS" "$DATE" "$APPLY" "$SET" <<'PY'
import difflib, re, sys
from datetime import date
from pathlib import Path

tag, commit, gnu, darwin, sums, day, apply, aset = sys.argv[1:9]
DV = f"V{aset[1:].upper()}_DATE"  # V0110_DATE / V0111_DATE
runf, verf = f"research/experiments/run_{aset}.sh", f"research/analysis/scripts/verify_{aset}_data.py"
ver, c7, today = tag[1:], commit[:7], date.today().isoformat()
dec = "D18"
changes = {}

def edit(path, fn):
    p = Path(path)
    old = p.read_text()
    new = fn(old)
    if new != old:
        changes[p] = (old, new)
    return new

def sub1(pat, repl, s, path, flags=re.M):
    n = len(re.findall(pat, s, flags))
    if n == 0:
        raise SystemExit(f"{path}: pattern not found: {pat}")
    return re.sub(pat, repl, s, flags=flags)

UD = ["research/experiments/rq5-cloud/cost/user-data.sh", "research/experiments/rq5-cloud/cost/user-data-hdfs-recheck.sh",
      "research/experiments/rq5-cloud/wan/user-data.sh", "research/experiments/rq5-cloud/tamper/user-data.sh",
      "research/experiments/rq5-cloud/scale/user-data.sh", "research/experiments/rq5-cloud/perf/user-data-broker.sh",
      "research/experiments/rq5-cloud/perf/user-data-sink.sh"]
for f in UD:
    def fn(s, f=f):
        s = sub1(r'^VTOP_VERSION=.*$', f'VTOP_VERSION={ver}', s, f)
        s = sub1(r'^VTOP_COMMIT=.*$', f'VTOP_COMMIT="{commit}"   # tag {tag} (decision {dec}); checked {today}', s, f)
        s = sub1(r'^TARBALL_SHA256=.*$', f'TARBALL_SHA256="{gnu}"   # = SHA256SUMS entry (SHA256SUMS {sums[:8]}…); '
                 f'cosign verify-blob OK (release.yml@refs/tags/{tag}), {today}', s, f)
        s = re.sub(r'pinned to v\d+\.\d+\.\d+ \(D\d+\)', f'pinned to {tag} ({dec})', s)
        return s
    edit(f, fn)

def vtoplab(s):
    key = f'"{tag}"'
    if key in s:
        return s
    line = (f'    # decision {dec} re-pin; archive checked against SHA256SUMS ({sums[:8]}…) and cosign '
            f'(release.yml@refs/tags/{tag}), {today}\n'
            f'    {key}: (REPO / ".tmp/vtop-engine-{tag}-dl/vtop-engine-{ver}-aarch64-apple-darwin/vtopctl", "{c7}"),\n')
    i = s.index("\n}\nVTOP_BUILD = ")
    return s[:i + 1] + line + s[i + 1:]
edit("research/experiments/lib/vtoplab.py", vtoplab)

def runner(s):
    s = sub1(rf'^D=\d{{8}}-{aset}$', f'D={day}-{aset}', s, runf)
    s = sub1(r'^ENGINE_COMMIT=.*$', f'ENGINE_COMMIT={c7}', s, runf)
    return s
edit(runf, runner)

edit("research/analysis/scripts/analyze.py", lambda s: sub1(rf'^{DV} = "\d{{8}}"$', f'{DV} = "{day}"', s, "analyze.py"))
def verifier(s):
    s = sub1(rf'^{DV} = "\d{{8}}"$', f'{DV} = "{day}"', s, verf)
    s = sub1(r'^BUILD = "[^"]*"(.*)$', f'BUILD = "{c7}"\\1', s, verf)
    s = sub1(r'^VERSION = "[^"]*"$', f'VERSION = "{ver}"', s, verf)
    return s
edit(verf, verifier)

for p, (old, new) in changes.items():
    sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), f"a/{p}", f"b/{p}"))
print(f"\n{len(changes)} file(s) {'written' if apply == '1' else 'would change (dry run; add --apply)'}")
if apply == "1":
    for p, (_, new) in changes.items():
        p.write_text(new)
PY

if [ "$APPLY" = 1 ]; then
  for f in research/experiments/rq5-cloud/*/user-data*.sh; do bash -n "$f"; done
  for f in research/experiments/rq5-cloud/{cost,wan,tamper}/user-data.sh research/experiments/rq5-cloud/cost/user-data-hdfs-recheck.sh; do
    bash "$f" --check-params
  done
  python3 -m py_compile research/experiments/lib/vtoplab.py research/analysis/scripts/analyze.py \
    "research/analysis/scripts/verify_${SET}_data.py"
  echo "ok: syntax and --check-params after the rewrite (perf/scale check theirs in launch.sh, which fills SESSION)"
fi
