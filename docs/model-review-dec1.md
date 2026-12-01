# Delegated model/explainability technical review

December 1, 2026. Supports #43/#44 and model-side #31. Per Nastassja's explicit
takeover, Codex performed this technical review on source based on merged main
`dc9a7c4ffe7648632e71a00821e28349e28673b2`. New audit code was local while
the checks ran. This is not Nastassja's personal verification, Yassin's approval,
an independent teammate run or a timed human rehearsal.

## Code/documentation checks

| Area | Code inspected | Checked finding |
| --- | --- | --- |
| RF | src/train_random_forest.py | Fits training data only; 100 trees, seed 42, n_jobs=-1; saves all effective params, labels, probabilities, matrix and provenance. |
| Inputs | RF validation + preparation documentation | Canonical five-class order, unique feature names, finite inputs and excluded target/IP/protocol fields match the documented 27-feature baseline. |
| SHAP | src/explain_shap.py | Ten seeded indices per true class; global mean absolute values over sample/output axes; class outputs over the same 50 records. |
| LIME | src/explain_lime.py | Training-data explainer, continuous discretization, classification, seed 42, predicted-class explanation, 1,000 samples, ten features. |
| Case selection | LIME and saved predictions | First correct per class plus first error: 0, 25, 5, 3, 31, 4864. |
| Provenance | src/explanation_provenance.py | Exact live model/data hashes checked before joblib loading; saved explanation configs identify metrics/model/data. |
| Written interpretation | docs/model-and-explainability.md | Configuration, sampling, selection and correlation/causality/generalization limits match implementation. |

The paper citations are the team's supplied-PDF review in
[paper-parameter-review.md](paper-parameter-review.md), not a newly acquired or
independently inspected PDF in this review. RF/Table 2 99.99%, missing numeric
RF recipe, IP encoding/scaling and Figure 4 population differences remain
explicitly separated from implementation choices.

## New reproducible artifact audit

`scripts/verify_committed_model_evidence.py` reconstructs the matrix from all
23,781 predictions and checks labels/probabilities, 23,767 correct/14 errors,
accuracy and per-class precision/recall/support. It checks recorded RF settings,
model/data identity metadata, explanation/metrics linkage, balanced SHAP indices,
27 global/135 class-feature entries and their aggregation, and all six LIME cases.

Both the primary result bundle and the saved Windows bundle pass. The audit
does not regenerate explanations, validate actual omitted model/NPZ binaries,
measure explainer stability or establish that members personally used the data.

### Windows text identity finding

The Windows metrics were hashed with CRLF newlines. This Linux checkout stores
the same text with LF. Reconstructing CRLF reproduces the recorded metrics hash
exactly; no JSON values were changed. The audit reports exact-byte matches
separately from proven line-ending conversions. It rejects other text changes.
Original manifests/configurations remain unchanged. The live model/NPZ hash
guard is unchanged and remains strict; archived-text handling is not a model
deserialization exception or evidence of fresh pipeline execution.

## Review outcome

No model/configuration/interpretation correction was required by this review.
The concrete documentation correction is responsibility: Nastassja now handles
the remaining model review/demo work, while Yassin retains implementation credit.
Use [Nastassja's handoff](nastassja-model-handoff.md) for cues, commands and Q&A.
The exact saved audit output is in results/model-review-dec1/artifact-audit.json.
Personal acceptance in #43, data-lead confirmation in #31 and actual rehearsal
in #44 remain explicitly pending rather than manufactured by this document.
