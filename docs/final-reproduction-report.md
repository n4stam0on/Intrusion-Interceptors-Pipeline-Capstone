# Intrusion Interceptors: consolidated reproduction report

Prepared December 1, 2026 for team review. Supports #37, #43 and #12.
This report consolidates implemented results; it is not instructor acceptance,
independent teammate verification, or a completed rehearsal.

> **Kien's December 1 evidence update for review in PR #54 (stacked on #53):** A corrected clean Windows checkout at `6bdf5cb` passes all 12 tests, full data verification, RF, SHAP and LIME in 97.969 seconds. [Recording and outputs](../results/kien-dec1-verification/README.md) report a clean working tree. This supplements the older dirty-tree recording described below. The [full source review](paper-parameter-review.md) also identifies Figure 4's class-distribution mismatch (paper normal 37.31% versus our prepared 72.34%). Source/version, selection and balancing remain unresolved; numerical closeness does not establish identical reproduction.

## Outcome and scope

The team implemented an offline five-class Random Forest pipeline using
MQTT-IoT-IDS2020 Bi-flow records. The recorded model correctly classified
**23,767 of 23,781 test records**, giving
**99.941129% accuracy** and **14 errors**.

The team's existing [paper-to-method map](methodology-map.md) identifies the
XMID-MQTT Table 2 Random Forest Bi-flow result, 99.99%, as the comparison.
The gap is **0.048871 percentage points below** that value.
The 99.16% Table 3 Linear SVM result is context, not the RF target.
The [full-paper review](paper-parameter-review.md) now confirms Table 2 on PDF
p.11 and records Sections 4.2/4.3 and Section 5. No numeric RF tree-count, depth,
seed or search recipe was found in the supplied 22-page PDF. These implementation
settings remain team choices; #28 awaits owner/reviewer acceptance of that record.

This is a baseline reproduction with documented deviations, not a claim of
identical paper implementation or production-network performance.

## Data provenance and preparation

The [official dataset record](https://doi.org/10.21227/bhxy-ep04) identifies
MQTT-IoT-IDS2020. The working copy came from the team-selected Kaggle mirror.
[Dataset and access](dataset-and-access.md) records five filenames, SHA-256
hashes and the distinction between the official source and mirror.
Matching those hashes identifies the tested replication files; equivalence
with an independently obtained official archive remains unverified.

The five files contain 259,379 raw rows. Selecting normal traffic from the
normal file and attack traffic from the four attack scenarios gives 157,009
rows. The preparation removes identifiers and within-class duplicate feature
vectors, leaving 118,901 records. The binary is_attack selection field is
excluded from features. A stratified 80/20 split with seed 42 gives
95,120 training rows and 23,781 test rows. Constant-feature selection uses
training rows only, with the same mask applied to test rows. The result has
27 numeric features.

The [decision record](preprocessing-decisions.md) separates paper steps from
team choices. IP removal, omitted Min-Max scaling, deduplication,
stratification, seed 42 and training-only constant selection must retain their
documented classifications. The paper-style encoding/scaling steps were not
silently added to the tested baseline.

## Model configuration

RandomForestClassifier uses 100 trees, random_state 42 and n_jobs -1.
Other effective settings include gini, bootstrap true, max_features sqrt,
unbounded max_depth and no class weighting. All effective parameters appear
in [metrics.json](../results/random_forest/metrics.json).
They are implementation settings, not paper-specified unless verified by
precise citations. The model fits training records only and predicts the
fixed holdout. No claim of an additional cross-validation or independent-session
experiment is made.

## Evaluation

Accuracy is 99.941129%. Macro precision, recall and F1 are
0.999551,
0.999323 and
0.999437 respectively.
The table below uses fractions, not percentages.

| Class | Precision | Recall | F1 | Test support |
| --- | ---: | ---: | ---: | ---: |
| normal | 0.999477 | 0.999709 | 0.999593 | 17202 |
| scan_A | 1.000000 | 1.000000 | 1.000000 | 400 |
| scan_sU | 1.000000 | 1.000000 | 1.000000 | 447 |
| sparta | 1.000000 | 1.000000 | 1.000000 | 2823 |
| mqtt_bruteforce | 0.998279 | 0.996906 | 0.997592 | 2909 |

Rows in the confusion matrix are actual classes. Columns are predicted classes.

| Actual / predicted | normal | scan_A | scan_sU | sparta | mqtt_bruteforce |
| --- | ---: | ---: | ---: | ---: | ---: |
| normal | 17197 | 0 | 0 | 0 | 5 |
| scan_A | 0 | 400 | 0 | 0 | 0 |
| scan_sU | 0 | 0 | 447 | 0 | 0 |
| sparta | 0 | 0 | 0 | 2823 | 0 |
| mqtt_bruteforce | 9 | 0 | 0 | 0 | 2900 |

All 14 errors occur between normal and MQTT brute-force traffic:
five normal records are predicted as brute force and nine brute-force records
are predicted as normal. Zero errors in the three other classes apply only to
this holdout, not all possible future traffic. Metrics, labeled CSV/PNG matrix,
test indices, predictions and class probabilities are
[committed together](../results/random_forest/).

The separate [training-majority reference](../results/reference_baseline/README.md)
predicts normal and scores 72.335057%, with zero attack recall. It was added
after the RF score was known and is explicitly retrospective. The port-feature
ablation is also exploratory, not an independent test or justification for
selecting a replacement baseline using holdout feedback.

## Explanation results

SHAP TreeExplainer uses 50 seeded test records, ten per true class.
The global ranking averages absolute attributions across those records and
model outputs. The top recorded features are backward byte count, forward byte
count and backward maximum packet length. The
[class table](../results/shap/class_feature_importance.csv) separates the five
output classes across the same sample. Balanced explanation sampling is not
population weighting, and attributions do not establish attack causation.

LIME explains the predicted class using 1,000 perturbations and ten features.
The deterministic cases are the first correct example per class and the first
error: indices 0, 25, 5, 3, 31 and 4864. Record 4864 is actual mqtt_bruteforce but
predicted normal. Signed weights explain a local surrogate, not global
importance. Correlation, perturbation realism and instability require caution.
The saved [SHAP/LIME configuration guide](model-and-explainability.md) links
outputs to exact model/data/metrics hashes.

## Reproducibility and evidence boundaries

The earlier Linux execution used Python 3.12.14 with the completion dependency pins and ran the data verifier,
training and explanations successfully. The verifier checks five source-file
hashes, repeat builds, six logical-array/name hashes, finite values and
partition separation. Synthetic tests check code behavior and cannot alone
establish real-data counts.

PRs #45–#52 are merged. The latest checked integrated code snapshot is
`1791a8da5abc392da98e9ec5005a5438965ee17c`, which passed all twelve unit tests.
[The issue evidence](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/44#issuecomment-7320354900)
records that post-merge check.

The committed [terminal recording and manifest](../results/demo-backup/) show
eight actual commands completing in 37.379 seconds. That recording started
from main 6aad99b with the recorder/tests added locally, and its manifest
discloses a dirty tree and recorder hash. The earlier stored RF metrics also
disclose their own runtime source and dirty-tree status. Do not relabel either
as a clean execution of the later publication commit.

The later Windows run at `6bdf5cb` uses Python 3.12.10 with the same direct
completion pins, removes the case-colliding legacy dependency filename and
records a clean worktree. It passes all 12 tests and the full data/RF/SHAP/LIME
pipeline in 97.969 seconds, with six baseline logical hashes and explanation
provenance checked. See [Kien's execution record](../results/kien-dec1-verification/README.md).
This supersedes the older recording for a clean-source Windows demonstration;
installation was prepared beforehand and is not captured in that recording.

To create a new isolated recording from a checkout with locally obtained raw data:

```bash
python -m pip install -r requirements.txt
python scripts/run_demo.py --input-dir data/raw/kaggle-replication
```

The [demo guide](demo-backup.md) explains offline playback, failure handling,
generated artifact locations and trusted-model loading.
Historical Python 3.11/data-specific lockfiles represent separate environments
and should not be layered into the completion environment.

## Published findings and remaining acceptance

The [full-paper review](paper-parameter-review.md) now supplies a PDF fingerprint
and exact pages. Figure 4 on PDF p.7 gives 37.31% normal Bi-flow traffic, compared
with 72.34% in our prepared data. These paper percentages are not exact counts.
The review found no numeric RF tree/depth/seed recipe; our settings remain team
choices, pending owner/reviewer acceptance in #28.

For #14/#8, compare matching stages: raw files, selected rows, deduplicated
records and train/test partitions. The discrepancy alone does not identify a
cause or establish a dataset error. Official-source equivalence and the paper's
selection/balancing steps remain unresolved.

The published clean Windows manifest records **97.969 seconds**, excluding
installation, at executed source `6bdf5cb5ee1c3166d77bbf4bfde3b588bfe2d28d`.
Evidence publication `004f2387e9b520db9bec3e27b02b4db75a27f92a` is a
different revision. The roughly 109-second initial run is historical, as is the
separate 37.379-second recording with its own provenance. Reserve a proposed
three-minute demo slot with transitions and measure on the actual presentation
machine. No command recording constitutes a human rehearsal or another
teammate's attestation.

## Interpretation and next experiments

Close accuracy does not establish an identical reproduction. Known limits are
preprocessing deviations, software/split differences, mirror provenance and
the random stratified holdout. Explanations describe a particular fitted model.

A proposed fidelity experiment would fix raw-file hashes and partition
membership, then compare this baseline with a separately specified encoding/
scaling configuration. Fit learned transforms on training data only.
Hypothesis: scaling alone may affect trees little, while encoded identifiers
may alter shortcut reliance. This experiment has not run and no outcome is
guaranteed. Independent labeled MQTT traffic or reliable session identifiers
covering every class would be needed for a separate generalization study.

## Contributions and remaining acceptance

Original authorship, review and AI assistance remain distinct in
[CONTRIBUTIONS.md](../CONTRIBUTIONS.md). Nastassja coordinates documentation,
Kien leads preprocessing, Mia leads evaluation, and Yassin leads RF/SHAP/LIME.
Role summaries do not substitute for individual evidence or team confirmation.

Before final submission, attach the teammate's reported successful verification,
review the supplied #28 full-paper findings and complete #43's model-document review,
collect contribution confirmations, confirm speaking roles/deck access,
rehearse on the presentation machine, and verify instructor/Canvas requirements.
The AI terminal recording is not a human rehearsal or narrated screen recording.
See [submission readiness](submission-readiness.md) for the live checklist.

## References

- Zeghida, H., Boulaiche, M., Chikh, R. et al. XMID-MQTT: explaining machine
  learning-based intrusion detection system for MQTT protocol in IoT environment.
  International Journal of Information Security 24, 128 (2025).
  https://doi.org/10.1007/s10207-025-01036-w
- MQTT-IoT-IDS2020 official dataset record: https://doi.org/10.21227/bhxy-ep04
- Team methods, measurements and provenance: the linked repository files above.
