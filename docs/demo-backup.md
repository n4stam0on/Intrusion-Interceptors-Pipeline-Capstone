# Repeatable demonstration and offline backup

Supports #44 and #12. This records actual software execution, not a human
rehearsal or successful live presentation. Confirm speaking roles/timing in #30.

## Current committed backup

Use [the clean Windows recording](../results/kien-dec1-verification/README.md)
for the final clean-source backup. It records source `6bdf5cb`, Python 3.12.10,
a clean worktree and eight commands in 97.969 seconds excluding installation.
Open its `playback.html` locally; `transcript.txt` and `manifest.json` provide
searchable output and provenance. The earlier `results/demo-backup/` run is
historical and retains its disclosed dirty-tree state. Neither is human rehearsal.

## Run on the presentation machine

Activate the tested Python 3.12 environment and obtain the five verified Bi-flow
CSVs locally. From the repository root:

```bash
python scripts/run_demo.py --input-dir data/raw/kaggle-replication
```

The runner executes Python/version checks, pip check, the unit tests, two-run
data verification, preprocessing, Random Forest, SHAP and LIME. It stops on the
first failed command. New outputs go into a unique ignored results/demo-runs/
directory, so the committed evidence and previous runs remain unchanged.

Open the generated playback.html in a browser. It works offline, with play/pause,
restart, speed selection and complete-output controls. session.cast uses the
asciinema v2 recording format, transcript.txt contains actual output, and
manifest.json records command exit codes, timings, source commit and dirty-tree
state. The browser player needs no downloaded player or external website.

## Presentation use

1. Show the source revision and environment before the live command.
2. Explain the verified 95,120/23,781 split and 27 features.
3. Show 23,767 correct predictions and the 14-error labeled matrix.
4. Show the SHAP output and LIME error case, retaining sampling/causality limits.
5. If live execution fails, state the failure and label the backup as a saved run.

The full execution takes longer than one speaking segment. Rehearse and select
what to show live versus as dated saved evidence. Do not claim that 4x playback
is the actual runtime. A recording made by Codex is AI-run backup evidence, not
the model speaker's rehearsal or an independent teammate attestation.

Do not commit raw data, NPZs, models or all contents of demo-runs/. Review the
recording for machine paths or sensitive output before sharing. A final human
screen recording and rehearsal duration remain separate checklist items.
