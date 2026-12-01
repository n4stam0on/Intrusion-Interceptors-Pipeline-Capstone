# Thursday submission readiness

Target: Thursday, December 3, 2026. Updated December 1.
Check only with linked evidence. Instructor requirements take precedence.

## Technical work completed

- [x] Integrate PRs #45–#52, preserving training-only feature selection and original contribution evidence.
- [x] Verify the five source hashes and six logical-data hashes; recorded split is 95,120 / 23,781 / 27 features.
- [x] Save RF predictions, per-class metrics and labeled confusion-matrix CSV/PNG.
- [x] Record 23,767 correct predictions, 14 errors and 99.941129% accuracy separately from the paper comparison.
- [x] Run SHAP/LIME with model/data provenance and save global, class-level and local outputs.
- [x] Pin the completion environment and pass twelve unit tests on integrated main commit `1791a8da5abc392da98e9ec5005a5438965ee17c`.
- [x] Commit the repeatable demo runner, real terminal-output recording and offline backup.
- [x] Prepare the [editable ten-slide draft](https://chatgpt.com/space/page_ee846e4f0d248191858111fd15fb7ccb), contribution overview and next-experiment explanation.
- [x] Prepare a proposed [speaking plan](team-presentation-handoff.md). Its original eleven-minute schedule is provisional: the teammate-reported approximately 109-second full run exceeds the planned 60-second demo slot. Revise and rehearse before accepting the timing.
- [x] Refresh all eleven Wiki content pages and label older evidence snapshots historical.

The [consolidated report](final-reproduction-report.md) links the current
evidence. Its full-paper parameter check and human acceptance still need
completion. The committed demo recording is AI-run terminal evidence, not
a human rehearsal or narrated screen recording. Recorded runtime commits and
dirty-tree states must remain visible rather than relabeled as later commits.

## Remaining work in order

1. [ ] **#19 / #6 — successful teammate evidence:** attach the run already reported by the coordinator, including identity, source commit, Python/packages, test output and real-data verifier. Do not count the App Control-blocked attempt as a pass.
2. [ ] **#28 — full-paper source check:** review the team's paper PDF and record exact RF-setting citations, or explicitly identify settings as team choices/unverified. The publisher preview is insufficient for this check. Review the teammate-reported class-distribution discrepancy using exact paper counts/page references and matching preparation stages; the progress screenshot alone is not source evidence.
3. [ ] **#14 / #8 — data and fidelity acceptance:** resolve the data-owner checkpoint dependencies and confirm the documented paper deviations; do not silently mark omitted paper steps implemented.
4. [ ] **#43 — model-document approval:** model owner checks final interpretation, parameters, sampling and limitations against code/source.
5. [ ] **#38 / #13 — contribution confirmations:** each member supplies dated authorship/review evidence and confirms their entry. Record substitutions and AI assistance accurately.
6. [ ] **#30 — presentation agreement:** confirm deck access, speaking roles, instructor duration and a real rehearsal time.
7. [ ] **#40 / #42 / #44 / #12 — rehearsal and delivery:** test on the presentation machine, time the complete talk, check live output and offline backup, and save actual rehearsal/recording evidence. Reconcile the reported 109-second run with the proposed 60-second demo slot; preserve the recording's actual source revision and clean/dirty state.
8. [ ] **#37 / #10 — final consistency/sign-off:** reconcile the reviewed report, Wiki, slides and contribution records after the preceding decisions.
9. [ ] **Submission owner:** verify Canvas slot/deadline, required recording format and all required links/files, then submit. No Canvas submission or instructor acceptance is claimed here.

Tasks can progress in parallel. Dependency links control final closure, not
whether teammates can practice or review available material.

## Per-member immediate handoff

| Member | Next action | Expected evidence |
| --- | --- | --- |
| Nastassja | Coordinate final report/slide review and collect confirmations | Reviewed report, #30 speaking confirmation, #38 contribution record |
| Kien | Reconcile data acceptance and help verify the independent report | Final split/source hashes, resolved data checkpoint evidence |
| Mia | Confirm evaluation interpretation and practice results section | Matrix/support review, actual results-section timing |
| Yassin or explicitly agreed substitute | Finish source/model-doc check and practice RF/XAI section | #28 citations, #43 review, actual #44 rehearsal/recording |

Official-archive equivalence remains unverified. Retain that limitation unless
evidence resolves it. Do not infer exact reproduction or new-network
generalization from the high same-holdout accuracy.
