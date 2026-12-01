> **December 1 integration:** PRs #49/#45 and #46 are merged. This page preserves the original completion-run evidence. For the later 12-test Windows run and current source review, see [execution record](../results/kien-dec1-verification/README.md) and [final audit](final-audit-dec1.md).

# Model completion and review evidence

Executed December 1, 2026 by Codex on Nastassja's request. This is AI-run evidence,
not a teammate attestation, formal approval, or merged-main demonstration.

## Authorship and integration

- Preserve Yassin's RF/SHAP/LIME implementation from PR #45 commit
  `371aff13431f58a675824a8d713f8056411a27de`.
- Copy Kien's preprocessing, verifier, and preprocessing tests unchanged from
  PR #46 commit `3583e7d9b9dd50f5cf5a808d993b78ce01f40ae6`.
- Add RF output exports, validation, regression tests, and explanation provenance.
  The 100-tree model, seed 42, split, and sampling strategies remain unchanged.
- This branch is based on #45. It is a follow-up completion branch, not a claim
  that #45/#46/#47/#48 have been merged. Review integration before accepting it.

## Executed results

The five public Kaggle replication files downloaded successfully and their hashes
matched the values in Kien's verifier. Two rebuilds passed with 95,120 training
records, 23,781 test records and 27 features. All six logical array/name hashes
match the baseline report in #46, despite the separately recorded environment.

RF rerun: 23,767 / 23,781 correct, 14 errors, accuracy 99.94112947310878%.
The matrix has five normal records predicted as mqtt_bruteforce and nine
mqtt_bruteforce records predicted as normal. The other three classes have no
errors in this particular holdout.

SHAP ran on 50 test records, ten per class. This is a class-balanced explanation
subset, not a population-weighted global estimate. LIME explained one correct
record per class and one error. Neither explanation demonstrates causality.
Ten tests passed, including invalid-input and provenance regression tests.

## Saved artifacts

- `results/model-completion-data-verification.json`: repeated real-data checks.
- `results/random_forest/metrics.json`: metrics, environment, script/input/model hashes.
- `results/random_forest/classification_report.csv`: labeled per-class metrics.
- `results/random_forest/confusion_matrix.csv` and `.png`: true rows, predicted columns.
- `results/random_forest/predictions.csv`: test indices, labels and class probabilities.
- `results/shap/feature_importance.csv`, `.png` and `run_config.json`.
- `results/lime/lime_explanations.csv` and `run_config.json`.

The model joblib and LIME HTML files are local generated artifacts ignored by Git.
Rerun the commands below to regenerate them. Raw/processed data stays outside Git.
The explanation scripts now verify model and bundle hashes against training
metrics before loading the model, and obtain feature names directly from the NPZ.
Only load joblib models generated locally by trusted project code.

## Commands executed

Use the recorded environment in the result files. This run used Python 3.12.14,
NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, SHAP 0.54.1, LIME 0.2.0.1.
This is a tested alternate environment, not a replacement for the existing lockfile.

```bash
python src/verify_prepared_data.py --input-dir data/raw/kaggle-replication --report results/model-completion-data-verification.json
python src/preprocess_dataset.py --input-dir data/raw/kaggle-replication --no-csv
python src/train_random_forest.py
python src/explain_shap.py
python src/explain_lime.py
python -m unittest discover -s tests -v
```

Training metrics record the source commit, script hash and dirty-tree state.
Generated outputs cause a dirty tree and are disclosed rather than hidden.
Explanation run configs bind the model, bundle and training metrics by hash.

## PR assessment and remaining gates

All four existing PRs were open and individually mergeable at inspection.
No formal reviews or PR-triggered workflow runs were returned for #45/#46/#48.

- #46: strongest first integration candidate. The copied preprocessing/verifier
  passed full real-data execution here. Successful human reviewer execution is
  still missing under the team's stated acceptance process.
- #45: original algorithm runs successfully. The missing durable labeled outputs
  and explanation provenance are addressed by this follow-up; its integration
  still needs review against #46.
- #48: class mapping/reference changes are useful, but final RF evidence must
  point to the completed model outputs rather than the historical/reference run.
  Its retrospective majority reference must remain labeled retrospective.
- #47: documentation needs its final evidence links/status refreshed after the
  chosen integration. Another team member must review Nastassja's own PR.

No exact paper-method reproduction or independent-session generalization claim
is justified. IP removal and omitted scaling remain documented deviations.
Official IEEE archive equivalence remains unverified. Human review, approval,
final merged-main run, demo recording and rehearsal remain outstanding.
