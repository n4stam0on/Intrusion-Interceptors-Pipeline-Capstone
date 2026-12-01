# December 1 verification and source addendum

This supplements the coordinator's [consolidated final report](final-reproduction-report.md)
from PR #53. Keep that report as the main repository narrative.

Updated December 1, 2026. Technical evidence is Codex-assisted and author-side;
independent teammate acceptance, rehearsal and final submission are separate.

## Research question and selected claim

We rebuilt a five-class MQTT intrusion classifier and explanation pipeline to
compare against **XMID-MQTT's 99.99% Random Forest Bi-flow accuracy in Table 2**
(PDF p.11), using MQTT-IoT-IDS2020 and an 80/20 split. Table 3's 99.16% belongs
to Linear SVM. The purpose is a transparent, repeatable reproduction study,
including an honest account of mismatches, rather than a deployed detector.

Paper: [DOI 10.1007/s10207-025-01036-w](https://doi.org/10.1007/s10207-025-01036-w).
The [full-paper review](paper-parameter-review.md) records precise locations and
the fingerprint of the supplied 22-page source PDF.

## Dataset, labels and preparation

The [University of Strathclyde dataset record](https://pureportal.strath.ac.uk/en/datasets/mqtt-iot-ids2020-mqtt-internet-of-things-intrusion-detection-data/)
identifies MQTT-IoT-IDS2020. Our working files are the team-selected Kaggle
mirror, identified by five SHA-256 hashes in the verification report. Equivalence
to an independently obtained official archive is **unverified**.

Each file has 32 columns. Select normal rows from the normal capture and attack
rows from the four attack captures, excluding their background normal rows.
Construct the five-class target separately from model inputs.

| Class ID / scenario | Raw rows | Selected | Unique prepared | Train | Test |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 / normal | 86,008 | 86,008 | 86,008 | 68,806 | 17,202 |
| 1 / scan_A | 25,693 | 19,907 | 2,001 | 1,601 | 400 |
| 2 / scan_sU | 39,664 | 22,434 | 2,232 | 1,785 | 447 |
| 3 / sparta | 91,318 | 14,116 | 14,116 | 11,293 | 2,823 |
| 4 / mqtt_bruteforce | 16,696 | 14,544 | 14,544 | 11,635 | 2,909 |
| Total | 259,379 | 157,009 | 118,901 | 95,120 | 23,781 |

We validate schema/labels and finite numeric inputs, remove IPs, protocol and
`is_attack`, deduplicate within classes, reject cross-class feature collisions,
and split 80/20 with stratification and seed 42. Constant-feature selection fits
on training data only, then applies the same mask to test data. Removing
`bwd_num_urg_flags` leaves 27 numeric features. No encoder or scaler is fitted.
Observed missing/infinite retained-feature cells and cross-class collisions are
zero; 38,108 duplicate records are removed. These are specific checks, not proof
of the absence of every form of dataset bias or capture leakage.

## Rebuilt model and explanations

The RF uses 100 trees, seed 42 and `n_jobs=-1`. Effective parameters, versions,
feature/class order, data/model hashes and predictions are saved in metrics
and run-config files. Remaining effective scikit-learn defaults are recorded;
they are not attributed to the paper. No reproducible numerical RF recipe was
found in the full source PDF's RF discussion (Section 4.3, p.8; Section 5, p.10).

SHAP explains a seeded sample of 50 held-out records, 10 per class, and exports
global and class-level feature summaries. LIME explains six held-out records,
including an attack predicted as normal. Both saved configurations identify the
same model, prepared bundle and training metrics as the execution they explain.
These sampled post-hoc explanations describe model behavior; they do not prove
causal attack mechanisms, robustness or safety on new traffic.

## Results and comparison

| Experiment | Accuracy | Interpretation |
| --- | ---: | --- |
| Paper RF Bi-flow, Table 2 | 99.99% | Selected published claim |
| Team RF | 99.941129% | 23,767 / 23,781 correct; 14 errors |
| Training-majority reference | 72.335057% | Always predicts normal; zero attack recall |

The RF is **0.048871 percentage points below** the paper's reported value.
Our 14 errors comprise five normal records predicted as brute force and nine
brute-force records predicted as normal. The other three classes have no errors
on this holdout. Use saved unrounded per-class precision/recall/F1 and the labeled
matrix; the console report rounds values to 1.00.

The majority reference was implemented **retrospectively after RF**, not before
the paper method. That chronology does not satisfy a claim that the team scored
its simple reference before seeing RF results. Full reference evidence remains
in `results/reference_baseline/`.

## Reproducibility and execution evidence

PRs #46, #49/#45, #48, #47, #50, #51 and #52 are merged. The integrated source
at `1791a8d` has **12 tests**: the earlier six data tests plus model/XAI and
recording tests. [December 1 saved evidence](../results/kien-dec1-verification/README.md)
records passing tests, repeated real-data rebuilds, six logical hashes matching
the saved baseline, RF results and matched SHAP/LIME provenance.

The Windows run uses Python 3.12.10, NumPy 2.3.5, pandas 2.2.3, scikit-learn
1.8.0, SHAP 0.54.1 and LIME 0.2.0.1. Use `requirements-completion.txt` for this
environment. The older Python 3.11 lockfile and data-only constraints are
separate historical environments. Do not combine their dependency files or
assume model/NPZ bytes are identical across versions; compare logical hashes.

Windows revealed that main tracks both `Requirements.txt` and `requirements.txt`.
The case collision makes a fresh Windows checkout dirty. The review branch
removes the obsolete uppercase file and retains the existing lowercase pins.
The initial recording honestly records the dirty state; the corrected clean
checkout run at `6bdf5cb` passes all eight commands with a clean working tree.
Its command recording and outputs are in the saved evidence. Independent teammate successful-run evidence remains to be linked in
#19; Mia's blocked Windows pandas import is not a pass. AI-run evidence does not
substitute for that teammate's attestation.

To repeat from a new checkout, install the documented environment, place the
five raw CSVs locally, and run:

```powershell
python scripts/run_demo.py --input-dir data/raw/kaggle-replication --run-name final-reproduction
```

This executes version/package checks, all tests, data verification/preparation,
RF, SHAP and LIME, saving a manifest, transcript, offline playback and artifacts
under ignored `results/demo-runs/`. Use a new run name for every execution.

## Fidelity gaps and next experiment

The source paper describes IP encoding and Min-Max scaling (Section 4.2, p.7);
we remove IPs and omit scaling. Row selection, deduplication, stratification,
seed and constant-feature removal are documented team choices. Paper Figure 4
reports 37.31% normal Bi-flow traffic; our prepared dataset is 72.34% normal.
This is a material population/preparation discrepancy requiring reconciliation,
not evidence that the paper and team evaluated identical data.

Exact official-source equivalence, paper split membership, complete RF settings
and new-capture generalization remain unresolved. Ports can carry capture-specific
signals despite IP removal. Numerical closeness alone establishes neither exact
reproduction nor statistical equivalence.

First obtain the paper's exact files, row-selection/balancing rules, feature list,
split and model configuration. Then compare a separately specified paper-style
encoding/scaling variant on a fixed partition, fitting transforms on training
only. Report per-class and macro metrics as well as accuracy. This could reveal
which preparation choices affect the gap; it does not guarantee 99.99%. A separate
independent-capture experiment is required to test generalization.

## Contributions and final delivery

Nastassja coordinates documentation/presentation; Kien prepares and verifies data;
Yassin implements RF/SHAP/LIME; Mia evaluates and documents results. Follow-up
changes and AI assistance are attributed in [CONTRIBUTIONS.md](../CONTRIBUTIONS.md).
Each member still needs to confirm their own record. See the [final audit](final-audit-dec1.md)
for the December 3 slot, remaining deck/rehearsal, dashboard and submission checks.
