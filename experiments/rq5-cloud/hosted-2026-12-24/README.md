# Hosted repeats of the file and Kafka comparisons (23 and 24 December 2026)

GitHub-hosted runs of the vtop-engine repository's own comparison harness. They re-test cells of the EC2 round in
`../bench-c6i-v0111/` with corrected tool settings. They ran later engine builds than v0.11.1, on shared runners, against
MinIO, so they qualify that round and replace none of its numbers. The numbers after the name are the GitHub Actions run
id and attempt in `allamiro/vtop-engine`.

| Directory | Engine and harness commit | What it re-tests |
|---|---|---|
| `spool-hosted-crash-51507082475-1` | 21939311 | file source, kills K1 to K3, corrected settings |
| `spool-hosted-rotation-51507078900-1` | 21939311 | file source, rotation cells, corrected settings |
| `spool-hosted-rotation-51538017392-1` | 8d59fa63 | the same rotation cells with the EC2 round's settings |
| `archive-hosted-disk-buffer-51540392043-1` | e7890a30 | Kafka source, Vector, kill K2, ten runs per profile |
| `spool-smoke-51274270415-1` | 1b54ac7a | a smaller earlier run with the EC2 round's Fluent Bit settings; log excerpt of a rejected chunk |

What they show is in `hypotheses.md` (H4.5, update of 2026-12-25) and `RESULTS.md`.

Each directory holds the harness's rows (`spool.csv` or `archive.csv`), its kill log (`kills.csv`) and `environment.json`.
`SHA256SUMS` covers the files of the five directories. `analysis/scripts/december_repeats.py` recounts the rows of the
first four from the stored objects in the workflow artifacts. Those objects are not included here for their size, so the
script needs the downloaded workflow artifacts; they expire on GitHub.
