# Team Contribution Logs for Commits

This document tracks individual contributions made by each member of the Intrusion Interceptors team. Paper values, team results, and open-PR work must be labeled accurately.

## Nastassja Monreal
| Date | Time | Contribution | Related Issue/Commit |
|------|------|--------------|----------------------|
| 9/8/26 | 10:02 AM | Reviewed and resolved the outdated dataset mismatch. Confirmed MQTT-IoT-IDS2020 Bi-flow as the finalized dataset based on the submitted capstone proposal and updated project tracking accordingly. | [Issue #2](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/2) |
| 9/8/26 | 10:48 AM | Reviewed the completed paper and numerical-claim task. A later paper-table audit corrected the reproduction comparison to 99.99% Random Forest Bi-flow in Table 2; 99.16% is Linear SVM Bi-flow in Table 3. | [Issue #3](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/3) |
| 9/8/26 | 10:57 AM | Reviewed and closed the completed capstone proposal task. Confirmed the proposal was finalized, reviewed, signed by all team members, and submitted with the team's finalized project plan. | [Issue #4](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/4) |
| 9/8/26 | 11:08 AM | Reviewed and closed the separate clean-checkout reproducibility task after identifying that its verification requirements are covered by the project environment setup task. | [Issue #11](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/11) |
| 9/8/26 | 11:40 AM | Updated the main project README with the selected XMID-MQTT paper, MQTT-IoT-IDS2020 Bi-flow dataset, completed proposal, and then-current verification status. The numerical target was later corrected to 99.99% Random Forest Bi-flow, Table 2. | README update |
| 11/13/26 | Documentation session | Audited main and PRs #45–#46, added verified dataset/access, environment, preprocessing-decision, methodology, and README documentation in five commits, opened PR #47, and synchronized eight Wiki pages with the correct paper/team result mapping. | [PR #47](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/47) / Issues #18, #19, #20, #29, #30, #37, #38 |
| 11/17/26 | Documentation coordination | Recorded evidence and outcomes in #18/#19/#20/#29; corrected the setup-guide test block and documented the App Control blocker and separate synthetic/real-data verification steps. Independent testing remains pending. | [PR #47](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/47) |

## Kien Nguyen
| Date | Time | Contribution | Related Issue/Commit |
|------|------|--------------|----------------------|
| 9/3/26 | 5:54–5:55 PM | Created the dataset inspection script, dataset-verification procedure, and pull-request checklist for Sprint 1. | [Issue #1](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/1) / [PR #5](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/5) |
| 9/8/26 | 10:39–10:43 AM | Aligned the repository documentation with the finalized MQTT-IoT-IDS2020 Bi-flow dataset and documented its official source, archive details, and research-paper result question. | [PR #5](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/5) / [d90091e](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/commit/d90091ef3cd6d778b7a4619065fb720946ea12bc) / [6c7b1ff](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/commit/6c7b1ffa13183d2dcc77f1e539d510ca2a033535) |
| 9/8/26 | 10:46–10:54 AM | Downloaded the team-provided Kaggle replication, validated all five Bi-flow CSVs, and recorded schema, class, integrity, checksum, and reproducibility evidence. | [Issue #1](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/1) / [PR #5](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/5) / [0965f94](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/commit/0965f944769b94685f04b40e20d92f6bc6313020) |
| 9/8/26 | 4:48–5:03 PM | Built and tested the reproducible MQTT-IoT-IDS2020 Bi-flow preprocessing pipeline, including class construction, leakage controls, deduplication, feature documentation, class-balance reporting, and stratified train/test artifacts for the Random Forest handoff. | [Issue #14](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/14) / [PR #16](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/16) |
| 10/13/26 | 4:34 PM | Addressed PR #16 review: changed API/CLI defaults to 80/20, restored active binary-label validation, added regression tests, regenerated and verified X/y artifacts, and documented counts and remaining method decisions. | [PR #16](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/16) / [Issue #23](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/23) |
| 10/13/26 | 4:34 PM | Resolved PR #5 conflicts against current main, preserved the coordinator's updated dataset documentation, and recorded the confirmed Random Forest Bi-flow 99.99% Table 2 target. | [PR #5](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/5) / [Issue #21](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/21) |
| 11/5/26 | Data verification branch | Added training-only constant selection, six regression tests, two-run array/hash verification, constrained data dependencies, and model-handoff reports. Author-reported checks are recorded in the PR; independent successful verification is pending. | [PR #46](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/46) / head 76fe0b1cace7d494cc413245f18a48e4508098fe |
| 11/17/26 | — | Corrected #48 canonical class IDs and multiclass metric definitions; corrected/moved the raw-inventory dashboard; implemented and executed a retrospective train-majority reference against six hash-verified arrays, saved JSON/CSV evidence, and checked invalid class-order/hash rejection. Author-side work, not Mia's independent verification. | [PR #48](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/48) / `results/reference_baseline/README.md` |
| 11/5/26 | Verification session | Reviewed Kien's notebook checkpoints and Wiki, added a two-run data verifier and demonstration guide, fixed constant-feature selection to use training data only, tested six regressions, and reproduced PR #45's baseline accuracy with identified data arrays. Recorded environment drift and supplied data-path package constraints. | Issues #21, #23, #31, #32, #39, #40; verification branch |
| 11/17/26 | Verification support | Added a browser-runnable reviewer notebook to PR #46 for the Windows pandas App Control blocker; it records exact commit, six tests, verified real-data counts, environment, and a downloadable evidence ZIP. Re-reviewed the corrected Wiki and documented the required #46-before-#45 merge order. Author-side checks are distinct from teammate attestation. | PR #46; Issues #23, #32, #39 |
| 11/17/26 | Course audit | Compared the live course hub and presentation rubric against main, four open PRs, issues and corrected Wiki; documented completed versus pending work, integration order and final-delivery requirements in docs/capstone-readiness.md, with evidence-backed tracking updates. | PR #46; shared capstone issues |
| 11/17/26 | Completion tracking | Published the consolidated Wiki reproduction report and follow-up reference results; corrected #48 class mapping/dashboard and implemented the retrospective training-majority reference; audited assigned checkpoints, closed merged loading #21, updated evidence checkboxes, and reconciled six active Project items plus PR #46. Independent acceptance and human presentation gates remain pending. | Wiki commits a61bc65/bd74a3c; PR #48 commit 5f480fd; docs/kien-completion-status.md |
| 11/17/26 | Presentation preparation | Prepared an editable dataset/preprocessing section with five main slides, two hidden backups, speaker notes, a timed practice script, short fallback, demo commands and Q&A. Actual rehearsal, team-deck integration and recording remain pending. | Issue #40; docs/kien-presentation-practice.md |
| 12/1/26 | Final audit, Codex-assisted | Read both project group histories back to creation; reran 12 tests and the integrated data/RF/SHAP/LIME pipeline on Windows from a clean worktree; matched six logical baseline hashes and explanation provenance; checked the supplied full paper and documented exact pages plus the Figure 4 distribution mismatch; connected UIW-PMD and prepared current report, cues and remaining-work handoff. This is Kien-requested AI-assisted work, not another member's attestation or a rehearsal. | `results/kien-dec1-verification/`; `docs/final-audit-dec1.md`; `docs/paper-parameter-review.md` |
| 12/1/26 | UIW-PMD backup, Codex-assisted | Connected/refreshed the official dashboard; inspected Activity, progress and all-member Analytics; saved original JSON, genuine contribution/progress/activity and recorded-output screenshots; prepared attribution caveats, dashboard speaking notes and Kien's Thursday checklist. Human rehearsal and personal confirmation remain pending. | `results/uiw-pmd-dec1/`; `docs/kien-thursday-checklist.md`; #38/#40 |
| 12/1/26 | Delegated final data review, Codex-assisted | Rechecked current main data/method/report documentation, corrected the target-column name and stale review/scaling wording, passed all 16 current tests, rehashed five real sources and six saved NPZ arrays, audited both committed result bundles, and supplied Kien-side acceptance/limitations and speaking handoff. Factual contribution attribution is checked; actual human rehearsal, display check and lead attestations remain pending. | `docs/kien-final-review-dec1.md`; `results/kien-final-review-dec1/`; #39/#31/#38/#30/#8/#14 |

| 12/2/26 | Final handoff, Codex-assisted | Aligned Kien slides 4–6 to the updated 13-slide guide, corrected obsolete notebook/demo instructions, checked actual Mia lead acceptance against five source hashes, and ran fresh main bdcafb6 with an external prepared environment/raw data: 16 tests plus verifier/RF/SHAP/LIME passed. Actual logs and offline playback saved. Human rehearsal and independent teammate execution remain separate. | `docs/discord-handoff-dec2.md`; `results/kien-dec2-verification/`; #30/#31/#40 |

## Mia Gonzalez
| Date | Time | Contribution | Related Issue/Commit |
|------|------|--------------|----------------------|
| 11/16/26 | Verification attempt | Independently checked out PR #46, installed dependencies, and attempted unit tests and a direct pandas import. Windows Application Control blocked DLL loading before project code ran. This is review effort, not successful verification. | [PR #46 evidence](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/46#issuecomment-6939465756) |
| 11/16/26 | Evaluation branch | Added class-balance dashboard, evaluation plan, and baseline evaluation documentation. PR #48 merged December 1 after preserving Kien's separate follow-up records. Its earlier missing-matrix finding is historical; #49 supplied the saved matrix. | [PR #48](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/48) / Issues #24, #25, #26 / [6c884a068badc57ebe3ab02197a688f8188e818e] |
| 11/17/26 - 11/30/26 | Dataset analysis | Analyzed BI-Flow MQTT dataset class balance and data quality. Documented attack vs. benign traffic distribution and created supporting visualizations used in project evaluation documentation. | [Issue #24](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/24) | 
| 11/17/26 - 11/30/26 | Evaluation planning | Defined the Random Forest evaluation methodology, including performance metrics, validation criteria, comparison process, and reproducibility documentation. | [Issue #25](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/25) | 
| 11/18/26 - 11/30/26 | Baseline evaluation | Generated, documented, and reviewed baseline Random Forest evaluation metrics, including accuracy, precision, recall, F1-score, and confusion matrix results. | [Issue #26](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/26) | 
| 11/25/26 - 12/01/26 | Results analysis | Analyzed model performance results and explainability findings. Documented observations, limitations, and implications for intrusion detection effectiveness. | [Issue #34](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/34) |
| 11/29/26 - 12/01/26 | Research comparison | Compared reproduced Random Forest performance against XMID-MQTT paper benchmarks and documented differences between reproduced and published results. | [Issues #15](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/15), [#33](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/33)| 
| 11/30/26 - 12/01/26 | Final metrics documentation | Consolidated final evaluation metrics, figures, confusion matrix evidence, and paper comparison results for project deliverables and final reporting. | [Issue #41](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/41) | 
| 11/30/26 - 12/01/26 | Presentation materials | Prepared evaluation results summaries, metrics visualizations, supporting evidence, and presentation content for progress and final project presentations. | Issues [#9](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/9), [#12](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/12), [#42](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/42) | 
| 12/01/26 | Contribution tracking | Maintained individual contribution records and supporting evidence to satisfy project documentation and grading requirements. | [Issue #13](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/13) |
| 12/02/26 |	Independent verification	| Executed notebooks/verify_pr46_colab.ipynb in Google Colab, verified tests and dataset run cleanly, and posted output screenshot and commit evidence. |	[Issue #19](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/19) / [3583e7d9b9dd50f5cf5a808d993b78ce01f40ae6] |
| 12/02/26 |	Final presentation & sign-off |	Reviewed final presentation slides 7–9 (results by class, paper gap analysis, generalization limitations), prepared Q&A notes, and confirmed contribution records. |	[Issue #38](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/38) |


## Yassin Khodir
| Date | Time | Contribution | Related Issue/Commit |
|------|------|--------------|----------------------|
| 11/13/26 | Model and evaluation branch | Implemented and evaluated the 100-tree Random Forest baseline, reproduced 99.9411% accuracy in a clean environment, generated SHAP/LIME outputs, tested port-feature sensitivity, and documented independent-traffic limitations. Merged December 1 with the separately attributed #49 completion changes. | [PR #45](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/45) / Issues #7, #17, #27, #28, #31 |

## Integration update — December 1, 2026

At Nastassja's request, Codex added durable RF exports, explanation provenance,
four additional tests, tested dependency pins and CI in #49, then integrated
#46, #49/#45 and #48. The AI-run main check passed ten tests and the full-data
verifier. This is AI-assisted work, not an independent teammate run. The
coordinator reports teammate verification complete, but its evidence link and
the member's own attestation still need attaching. Original authorship above
remains preserved.

## Coordinator-requested completion and documentation audit — December 1

At Nastassja's request, Codex completed/published the following separately
from original member authorship:

| Evidence | AI-assisted follow-up |
| --- | --- |
| PR #50 | Effective RF parameter record, class-level SHAP outputs, provenance/tests and completion environment checks |
| PR #51 | Repeatable demo recorder, actual terminal backup and recorder tests |
| PR #52 | Four-member proposed speaking cues and rehearsal forms |
| PR #53 | Consolidated reproduction report and submission-readiness index |
| PR #54, commit 905c994 | Resolved the report-stack conflict, preserved Kien's evidence and corrected timing to the clean run's 97.969 seconds |
| Main c31d10d | Post-merge twelve-test check passed; separate from the recorded full Windows run's source |
| Editable deck revision 6 | Updated comparison/baseline chronology, dataset limits, contributions and source/timing notes; export remains pending |
| Issues #28/#41/#42 | Evidence-backed configuration/results closures and results-preparation checklist reconciliation |

This records coordinator-requested AI assistance, not Nastassja's personal
independent execution, another member's review, or a human rehearsal. Member
confirmations and actual presentation contributions remain open in #38.

## Model/explainability takeover — December 1

Nastassja explicitly took over Yassin's remaining model/explainability work.
At her request, Codex inspected RF/SHAP/LIME code against the written guide,
added a standard-library audit of both committed result bundles and four
regression tests, and prepared her model speaking/demo/Q&A handoff. The audit
identified and precisely disclosed Windows CRLF-to-LF metrics serialization.
No original evidence/configuration was rewritten and no training algorithm or
live provenance guard was changed. See docs/model-review-dec1.md,
docs/nastassja-model-handoff.md and results/model-review-dec1/artifact-audit.json.
Personal review, rehearsal and speaking participation remain unconfirmed.
Yassin retains authorship of his original implementation.

## Final audit

### Coordinator-requested checklist follow-up - December 2

At Nastassja's request, Codex reviewed her supplied final to-do list against
current main `3106421`. All 16 tests passed in 6.392 seconds and both committed
result-bundle audits passed. Added docs/nastassja-final-checklist.md with task
evidence, direct choices/Q&A and a personal-confirmation template. This is
delegated preparation, not personal study, human verification or rehearsal.

Coordinator follow-up also includes reviewed/merged #57, completed technical
data-document review #39, Nastassja's explicit baseline/bundle acceptance in
#8/#31, and README slide access in #58. The older ten-slide Spaces draft is
saved at revision 10 with direct speaking text and an editable dataset diagram.
The new checklist refers to a different thirteen-slide deck whose sign-in-gated
artifact has not been approved or exported by this task. No email, access
invitation, Canvas submission or personal attestation is asserted. Original
credit and Mia's recent contribution entries remain unchanged.

Authorship and review are separate: a PR author's saved results are not an independent teammate attestation. All four members have linked evidence above; historical rows describe their original work dates.

- [ ] Each member verifies their own entry with a dated comment on #38.
- [ ] Independent successful data/setup verification is attached to #46/#19.
- [x] Labeled confusion matrix, predictions and per-class outputs supplied in #49 and integrated through #45.
- [ ] Final presentation slides, speaking contributions, demo recording, and rehearsal evidence are linked.
- [x] Final merged PR/commit references are recorded in the December 1 completion audit above; original dated rows retain their historical context.
- [ ] Contribution Summary Wiki is reconciled and the team approves the final record.
