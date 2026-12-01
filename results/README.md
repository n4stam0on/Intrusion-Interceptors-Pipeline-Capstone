# Results

This folder will contain the final experiment outputs, including:

- Evaluation Metrics
- Confusion Matrices
- ROC Curves
- Tables and Figures
- Comparisons with the Research Paper
- Notes about Reproduction Differences

## Current evidence (December 1, 2026)

- [Evaluation plan and canonical class IDs](random_forest_evaluation_plan.md)
- [Recorded Random Forest evaluation](random_forest/baseline_evaluation.md)
- [Retrospective training-majority reference](reference_baseline/README.md)
- [Raw-inventory dashboard](bi_flow_dataset_quality_dashboard.html)

The RF exports from #49 are now integrated through #45: saved predictions,
per-class metrics, a labeled confusion-matrix CSV/PNG, and SHAP/LIME run configs.
The merged code passed ten synthetic tests and the full-data verifier on
December 1. See [execution provenance](../docs/model-completion.md).

The coordinator reports that a teammate completed verification; the successful
teammate evidence still needs linking. AI-run evidence does not substitute for
that attestation. The dashboard's raw binary ratios are not the five-class
prepared train/test distribution. The majority reference remains retrospective.
