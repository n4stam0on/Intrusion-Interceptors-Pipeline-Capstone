# Nastassja's model/explainability takeover

December 1, 2026. Nastassja explicitly took over Yassin's remaining work.
Original RF/SHAP/LIME implementation remains credited to Yassin. This handoff
and the new artifact audit are coordinator-requested Codex assistance, not a
personal independent run or a completed rehearsal.

## What is ready

- Existing model and explanations are implemented and merged; do not rebuild
  a different classifier or substitute SVM's 99.16% for RF's comparison.
- [Technical review](model-review-dec1.md) checks code, configuration, predictions,
  matrix, SHAP selection/aggregation and LIME cases against the written guide.
- The new standard-library artifact checker audits both saved result bundles
  without loading joblib files, running training or obtaining raw data.
- [Clean Windows backup](../results/kien-dec1-verification/README.md) remains
  available. It is AI-assisted execution evidence, not your personal rehearsal.

## Your model explanation: proposed 45 seconds

“Our Random Forest uses 100 trees, seed 42 and n_jobs minus one. These are
team choices, not settings we found in the paper. The saved metrics record
every effective parameter and the software versions.

“The model fits 95,120 training records and evaluates 23,781 separate test
records with 27 features. We exclude the target and identifiers from inputs.
The recorded result is 23,767 correct predictions and 14 errors, or 99.941129%.
We compare that with Table 2's 99.99% RF Bi-flow result, while disclosing the
different preprocessing and class proportions.”

## Your SHAP explanation: proposed 60 seconds

“TreeExplainer explains the fitted forest using 50 test records: ten randomly
selected per true class with seed 42. The global chart averages absolute
attributions over those records and all model output classes.

“Backward byte count has the largest recorded average importance, followed by
forward byte count and backward maximum packet length. The class table
separates the five model outputs over the same 50 records. It does not select
only correctly classified records or only records of that output's true class.

“The sample is balanced for explanation coverage, so it does not represent the
natural test population. SHAP describes this model's attribution behavior. It
does not establish that a feature causes an attack or that the ranking is stable
across models, seeds or networks.”

## Your LIME explanation: proposed 60 seconds

“LIME fits a local surrogate around an individual prediction. We initialize it
with training data, discretize continuous features, and use seed 42. Each case
uses 1,000 perturbations and ten explanatory features for the predicted class.

“We chose the first correct example per class and the first error, giving six
deterministic examples rather than a representative sample. For record 4864,
the true label is MQTT brute force and the model predicts normal. Positive
weights support that predicted normal class locally; they are not a global
feature ranking.

“Correlated features and unrealistic perturbations can affect the explanation.
Repeatability with a seed does not establish stability, fidelity or causality.”

## Commands you can explain and demonstrate

From the repo root, the saved-output check needs only Python's standard library:

```bash
python scripts/verify_committed_model_evidence.py
python scripts/verify_committed_model_evidence.py --results-dir results/kien-dec1-verification
```

These commands audit stored outputs only. Say so before showing them; they do
not substitute for the rubric's pipeline reproduction. For the complete live
pipeline, prepare the documented environment and obtain the raw CSVs locally:

```bash
python scripts/run_demo.py --input-dir data/raw/kaggle-replication
```

The runner includes dependency/tests, data verification/preparation, RF, SHAP
and LIME. The saved Windows run took 97.969 seconds excluding installation.
Reserve about three minutes including transitions, test the actual machine,
and use the dated backup truthfully if a live step fails.

## Questions to practice

| Question | Answer boundary |
| --- | --- |
| Why 100 trees and seed 42? | Recorded team choices, no numerical RF recipe found in the supplied PDF review. |
| Did we reproduce exactly? | No identical-pipeline claim: IP/scaling, class proportions, source/split differences remain. |
| Why isn't accuracy sufficient? | Explain supports, macro metrics and the 14 normal/brute-force errors. |
| Is SHAP causal? | No; model attribution on a small balanced sample. |
| Do positive LIME weights mean malicious traffic? | No; they support the explained predicted class locally, which can be normal. |
| Is the checker a fresh training run? | No; it validates consistency of committed evidence. |
| Is a changed Windows text hash corruption? | This audit proves the metrics difference is LF/CRLF only; exact bytes and converted-text matches are labeled separately. |

## Still requires your actual action

- Read the review and personally accept/correct the interpretation in #43.
- Practice these cues aloud, measure time and record results in #44.
- Confirm model/data handoff with Kien and Mia in #31.
- Record takeover and actual speaking work separately from Yassin's original
  authorship in #38. Do not confirm his own contribution entry on his behalf.

Taking over these sections gives Nastassja approximately 5:30 of the existing
13-minute proposal, including her original sections. Kien has 4:45 with demo,
Mia 2:45. This is a proposal, not team agreement. The course requires every
member to present their own contributed stories; covering technical material
does not waive that requirement for Yassin. Agree an accurate speaking plan or
obtain instructor direction if a member will not participate.
