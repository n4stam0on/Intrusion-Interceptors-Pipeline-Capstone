# Team Contribution Logs for Commits

This document tracks individual contributions made by each member of the Intrusion Interceptors team.

## Nastassja Monreal
| Date | Time | Contribution | Related Issue/Commit |
|------|------|--------------|----------------------|
| 9/8/26 | 10:02 AM | Reviewed and resolved the outdated dataset mismatch. Confirmed MQTT-IoT-IDS2020 Bi-flow as the finalized dataset based on the submitted capstone proposal and updated project tracking accordingly. | [Issue #2](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/2) |
| 9/8/26 | 10:48 AM | Reviewed and closed the completed paper and numerical claim selection task. Confirmed the finalized XMID-MQTT paper and 99.16% Random Forest multiclass accuracy reproduction target documented in the submitted proposal. | [Issue #3](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/3) |
| 9/8/26 | 10:57AM | Reviewed and closed the completed capstone proposal task. Confirmed the proposal was finalized, reviewed, signed by all team members, and submitted with the team's finalized project plan. | [Issue #4](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/4) |
| 9/8/26 | 11:08AM | Reviewed and closed the separate clean-checkout reproducibility task after identifying that its verification requirements are already covered by the project environment setup task. | [Issue #11](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/11) |
| 9/8/26 | 11:40AM | Updated the main project README to reflect the finalized XMID-MQTT paper, MQTT-IoT-IDS2020 Bi-flow dataset, 99.16% Random Forest reproduction target, completed proposal, and current dataset verification status. | README update |


## Kien Nguyen
| Date | Time | Contribution | Related Issue/Commit | 
|------|------|--------------|----------------------|
| 9/3/26 | 5:54-5:55 PM | Created the dataset inspection script, dataset-verification procedure, and pull-request checklist for Sprint 1. | [Issue #1](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/1) / [PR #5](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/5) |
| 9/8/26 | 10:39-10:43 AM | Aligned the repository documentation with the finalized MQTT-IoT-IDS2020 Bi-flow dataset and documented its official source, archive details, and research-paper result question. | [PR #5](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/5) / [`d90091e`](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/commit/d90091ef3cd6d778b7a4619065fb720946ea12bc) / [`6c7b1ff`](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/commit/6c7b1ffa13183d2dcc77f1e539d510ca2a033535) |
| 9/8/26 | 10:46-10:54 AM | Downloaded the team-provided Kaggle replication, validated all five Bi-flow CSVs, and recorded schema, class, integrity, checksum, and reproducibility evidence. | [Issue #1](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/1) / [PR #5](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/5) / [`0965f94`](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/commit/0965f944769b94685f04b40e20d92f6bc6313020) |
| 9/8/26 | 4:48-5:03 PM | Built and tested the reproducible MQTT-IoT-IDS2020 Bi-flow preprocessing pipeline, including class construction, leakage controls, deduplication, feature documentation, class-balance reporting, and stratified train/test artifacts for the Random Forest handoff. | [Issue #14](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/14) / [PR #16](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/16) |

| 10/13/26 | 4:34 PM | Addressed PR #16 review: changed API/CLI defaults to 80/20, restored active binary-label validation, added regression tests, regenerated and verified X/y artifacts, and documented counts and remaining method decisions. | [PR #16](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/16) / [Issue #23](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/23) |
| 10/13/26 | 4:34 PM | Resolved PR #5 conflicts against current main, preserved the coordinator's updated dataset documentation, and recorded the confirmed Random Forest Bi-flow 99.99% Table 2 target. | [PR #5](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/5) / [Issue #21](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/21) |

| 10/13/26 | 4:34 PM | Addressed PR #16 review: changed API/CLI defaults to 80/20, restored active binary-label validation, added regression tests, regenerated and verified X/y artifacts, and documented counts and remaining method decisions. | [PR #16](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/16) / [Issue #23](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/23) |
| 10/13/26 | 4:34 PM | Resolved PR #5 conflicts against current main, preserved the coordinator's updated dataset documentation, and recorded the confirmed Random Forest Bi-flow 99.99% Table 2 target. | [PR #5](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/5) / [Issue #21](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/21) |

| 11/17/26 | — | Corrected #48 canonical class IDs and multiclass metric definitions; corrected/moved the raw-inventory dashboard; implemented and executed a retrospective train-majority reference against six hash-verified arrays, saved JSON/CSV evidence, and checked invalid class-order/hash rejection. Author-side work, not Mia's independent verification. | [PR #48](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/48) / `results/reference_baseline/README.md` |

| 11/5/26 | Verification session | Reviewed Kien's notebook checkpoints and Wiki, added a two-run data verifier and demonstration guide, fixed constant-feature selection to use training data only, tested six regressions, and reproduced PR #45's baseline accuracy with identified data arrays. Recorded environment drift and supplied data-path package constraints. | Issues #21, #23, #31, #32, #39, #40; verification branch |

| 11/17/26 | Verification support | Added a browser-runnable reviewer notebook to PR #46 for the Windows pandas App Control blocker; it records exact commit, six tests, verified real-data counts, environment, and a downloadable evidence ZIP. Re-reviewed the corrected Wiki and documented the required #46-before-#45 merge order. Author-side checks are distinct from teammate attestation. | PR #46; Issues #23, #32, #39 |

| 11/17/26 | Course audit | Compared the live course hub and presentation rubric against main, four open PRs, issues and corrected Wiki; documented completed versus pending work, integration order and final-delivery requirements in docs/capstone-readiness.md, with evidence-backed tracking updates. | PR #46; shared capstone issues |

| 11/17/26 | Completion tracking | Published the consolidated Wiki reproduction report and follow-up reference results; corrected #48 class mapping/dashboard and implemented the retrospective training-majority reference; audited assigned checkpoints, closed merged loading #21, updated evidence checkboxes, and reconciled six active Project items plus PR #46. Independent acceptance and human presentation gates remain pending. | Wiki commits a61bc65/bd74a3c; PR #48 commit 5f480fd; docs/kien-completion-status.md |

| 11/17/26 | Presentation preparation | Prepared an editable dataset/preprocessing section with five main slides, two hidden backups, speaker notes, a timed practice script, short fallback, demo commands and Q&A. Actual rehearsal, team-deck integration and recording remain pending. | Issue #40; docs/kien-presentation-practice.md |

## Mia Gonzalez
| Date | Time | Contribution | Related Issue/Commit | 
|------|------|--------------|----------------------|

## Yassin Khodir
| Date | Time | Contribution | Related Issue/Commit | 
|------|------|--------------|----------------------|
