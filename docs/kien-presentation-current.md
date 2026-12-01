# Kien's current dataset and preprocessing cues

December 1 update for the coordinator's team deck. These are prepared cues,
not a measured rehearsal. Confirm the final slide numbering with Nastassja.

## Dataset slide — about 75 seconds

“My responsibility is turning the raw MQTT-IoT-IDS2020 Bi-flow files into
repeatable model inputs. Bi-flow summarizes traffic in both directions.

“We start with five scenario files and 259,379 raw rows. We select normal rows
from the normal capture and attack rows from each attack capture. After removing
duplicate feature records, 118,901 unique labeled records remain.

“We separate the target from the inputs and remove IPs, protocol and the binary
is-attack field. That binary field would reveal part of the answer. We detect
constant features using training data only and apply the same mask to the test
set. The final model has 27 numeric inputs.

“A stratified 80/20 split with seed 42 produces 95,120 training records and
23,781 test records. We save the class counts, feature order and checksums so
the model lead can use the same prepared data.”

Cues: **five files → select rows → deduplicate → separate answer → 27 inputs → 80/20**.

## Verification half-slide — about 30 seconds

“The recorded clean pipeline run passed twelve tests. The later integrated
review adds four artifact-audit tests; all sixteen pass in the latest check. The real-data
verifier rebuilds the split twice, checks the saved round-trip and duplicate
separation, and matches all six logical hashes from the recorded baseline.
The merged model rerun still gives 99.9411% accuracy. These saved checks were
AI-assisted author-side runs. A different teammate's successful log still needs
to be attached as independent verification.”

Transition: “Nastassja will explain the Random Forest configuration and model.”
Her takeover changes the remaining speaking responsibility; Yassin retains
authorship of his original model implementation.

## Demo cues — allocate time after a real rehearsal

The final clean Windows recording took **97.969 seconds (about 98 seconds),
excluding installation**. The earlier roughly 109-second run is historical.
It does not fit a one-minute slot. Allow about three minutes with transitions,
or agree on a shorter clearly disclosed segment with the coordinator. Start
from a fresh checkout with the documented environment and local raw files ready.

```powershell
python scripts/run_demo.py --input-dir data/raw/kaggle-replication --run-name presentation-dec3
```

“This command records the actual execution. It runs the tests, verifies and
prepares the raw data, trains RF, and generates SHAP and LIME outputs. Watch for
the 95,120/23,781/27 counts and the resulting 99.9411% accuracy.”

Use a new run name on each attempt. If it fails, state that it failed and switch
to the dated saved recording. Do not describe playback as a successful live run.

## Answers to practice

- **Is this an exact paper reproduction?** No. We disclose different IP handling,
  omitted Min-Max scaling, deduplication and other team choices. Paper Figure 4
  also has different class proportions. Official-source equivalence and exact
  paper settings remain unresolved.
- **Why only numeric inputs?** We removed categorical identifiers; every retained
  feature is numeric, so no category encoder is needed in this baseline.
- **Did you eliminate all leakage?** We checked specific risks: answer columns,
  duplicate feature vectors and test-based constant selection. This does not
  establish performance on independent capture sessions or new networks.
- **Why 99.99% rather than 99.16%?** Table 2 is RF; Table 3 is Linear SVM.
- **What does a hash prove?** It identifies the tested file or logical array. It
  does not prove an untested official archive or deployment population matches.
- **What is still my job?** Understand these steps, review the final report,
  confirm my contribution record, and complete an actual timed rehearsal with
  the team. Another person's independent attestation cannot be written for them.
