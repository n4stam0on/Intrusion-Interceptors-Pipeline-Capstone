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
- Sixteen tests pass on current `main` (December 2 re-check)
- Independent teammate verification: Mia ran the PR #46 verification notebook (its tests and the full-data verifier) in Google Colab on December 2; Kien re-ran the full current pipeline from a fresh clone on December 2 (PR #60) ([#19](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/19))
- The 99.9411% result measures performance within this dataset's random 80/20 split, not on new networks; see [generalization limitations](docs/generalization-limitations.md)
- Contribution confirmations (#38) and the timed rehearsal records still need their final entries

## Final delivery — December 3

Our slot is **Thursday December 3, 3:20 PM, G014**, with **20 minutes total** for setup, talk, Q&A and disconnect. Use the [consolidated reproduction report](docs/final-reproduction-report.md), [full-paper citation review](docs/paper-parameter-review.md), [final audit](docs/final-audit-dec1.md) and [submission checklist](docs/submission-readiness.md). All final materials must be in the repository by December 3.

## Presentation slides

- [Final 13-slide deck (PDF)](presentation/Intrusion-Interceptors-presentation.pdf), with the [live-run plan and speaking order](presentation/README.md)
- [Editable deck](https://claude.ai/artifact/NEfhwdzSrMo8wrdmxiGMxW) (access is separate from GitHub; ask the coordinator if it does not open)
- Speakers: Nastassja (slides 1–3, 12–13), Kien (4–6, including the live run), Mia (7–9), Yassin (10–11; Nastassja if absent)
- The earlier ten-slide ChatGPT draft is superseded by this deck.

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
