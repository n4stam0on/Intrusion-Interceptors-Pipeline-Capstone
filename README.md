# Intrusion Interceptors

CIS 3370 Intrusion Detection Systems Capstone Project

## Project Goal

Our team will reproduce the Random Forest intrusion-detection experiment from the XMID-MQTT research paper using the MQTT-IoT-IDS2020 Bi-flow dataset. We will evaluate the reproduced Random Forest model and compare its performance with the 99.99% Bi-flow accuracy reported in Table 2 of the paper. We will also use SHAP and LIME to examine and explain the model's predictions.

## Experiment Scope

- **Research paper:** XMID-MQTT
- **Dataset:** MQTT-IoT-IDS2020
- **Feature representation:** Bi-flow
- **Model:** Random Forest
- **Paper comparison:** Table 2
- **Reported Random Forest Bi-flow accuracy:** 99.99%
- **Explainability methods:** SHAP and LIME

The 99.16% Bi-flow result in Table 3 belongs to Linear SVM and is not the primary reproduction target.

## Current Status

- M1 — Proposal and research selection completed
- Dataset loading and baseline preprocessing are on `main`
- PR #46's training-only feature selection and full-data verifier are merged
- PR #49's durable outputs and provenance checks are merged through PR #45
- PR #48's evaluation documentation, dashboard and retrospective majority reference are merged
- The recorded Random Forest accuracy is 99.9411%; this is the team result, not the paper's 99.99% result
- Twelve tests, the full-data verifier, RF, SHAP and LIME passed on integrated main source on December 1 (AI-assisted execution)
- Independent teammate evidence, final Wiki/report consistency, contribution confirmations and presentation rehearsal still need their final records

## Final delivery — December 3

Our slot is **Thursday December 3, 3:20 PM, G014**, with **20 minutes total** for setup, talk, Q&A and disconnect. Use the [consolidated reproduction report](docs/final-reproduction-report.md), [full-paper citation review](docs/paper-parameter-review.md), [final audit](docs/final-audit-dec1.md) and [submission checklist](docs/submission-readiness.md). All final materials must be in the repository by December 3.

## Presentation slides

- [Open the current editable ten-slide draft](https://chatgpt.com/space/page_ee846e4f0d248191858111fd15fb7ccb).
- Mia's main results section is slides 5–7: metrics, confusion matrix and paper comparison.
- Speaker-role notes still need reconciliation with Nastassja's model takeover. The linked draft is not a final exported deck or rehearsal record.
- Access to this ChatGPT draft is separate from GitHub access; ask the coordinator if it does not open. An offline `.pptx` copy has not yet been added to the repository. Export the reviewed deck through its menu and supply the file before marking the export requirement in #12 complete.

## Documentation

- [Coordinator's consolidated final report](docs/final-reproduction-report.md)
- [December 1 verification and source addendum](docs/reproduction-report.md)

- [Dataset and access](docs/dataset-and-access.md)
- [Dataset verification](docs/dataset-verification.md)
- [Environment setup](docs/environment-setup.md)
- [Preprocessing implementation](docs/preprocessing.md)
- [Preprocessing decisions and deviations](docs/preprocessing-decisions.md)
- [Paper-to-repository methodology map](docs/methodology-map.md)
- [Executed model and explanation evidence](docs/model-completion.md)
- [Ordered submission checklist](docs/submission-readiness.md)
- [Presentation and demo preparation](docs/presentation-preparation.md)
- [Four-member speaking plan and rehearsal handoff](docs/team-presentation-handoff.md)
- [Final model and explainability configuration](docs/model-and-explainability.md)
- [Issue execution order and blockers](docs/issue-execution-order.md)
- [Repeatable demo and offline backup](docs/demo-backup.md)

## Contribution overview

| Member | Original role and linked work |
| --- | --- |
| Nastassja Monreal | Documentation/coordination, #47, #18–#20, #29–#30, #37–#38 |
| Kien Nguyen | Dataset/preprocessing, #5, #16, #46 and separate #48 follow-up |
| Mia Gonzalez | Evaluation/dashboard and results reporting, #48, #24–#26, #33–#34, #41–#42, and blocked PR #46 review attempt |
| Yassin Khodir | RF/SHAP/LIME, #45, #17, #28, #35–#36, #43–#44 |

Codex-assisted completion and validation are separately disclosed in
CONTRIBUTIONS.md. This table describes evidenced work, not agreed grading credit
or confirmation that every member rehearsed or independently verified the code.

## Reproduction Reminder

Keep this chain consistent across code, issues, Wiki pages, reports, and slides:

**XMID-MQTT → MQTT-IoT-IDS2020 → Bi-flow → preprocessing → 80/20 split → Random Forest → evaluation → compare with paper → SHAP/LIME**

When the paper does not specify a choice, document it as a team decision instead of attributing it to the paper.
