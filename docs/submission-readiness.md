# Thursday submission readiness

Updated December 1, 2026. The teammate's [final audit](final-audit-dec1.md) records
Thursday December 3, 3:20 PM, G014, with a 20-minute total slot including setup,
talk, Q&A and disconnect. No human rehearsal or submission is claimed.

## Completed technical evidence

- [x] PRs #45–#54 merged, preserving original contributions and training-only feature selection.
- [x] Twelve tests passed on post-merge main `c31d10d`; the clean Windows run at `6bdf5cb5ee1c3166d77bbf4bfde3b588bfe2d28d` also passes twelve.
- [x] Data rebuild: 95,120 train / 23,781 test / 27 features; five source hashes and six logical baseline hashes checked.
- [x] RF predictions, per-class metrics and labeled matrix saved: 23,767 correct, 14 errors, 99.941129% accuracy.
- [x] SHAP/LIME outputs retain model/data/metrics provenance and global, class and local summaries.
- [x] Completion dependencies pinned; Windows fix removes obsolete uppercase Requirements.txt, retaining lowercase requirements.txt.
- [x] [Clean Windows execution](../results/kien-dec1-verification/README.md) records eight successful commands in **97.969 seconds**, excluding installation, with a clean working tree.
- [x] [Full-paper review](paper-parameter-review.md) documents pages, PDF fingerprint, RF/Table 2 and Figure 4 discrepancy. Owner/reviewer acceptance remains pending.
- [x] [Canonical report](final-reproduction-report.md), [verification addendum](reproduction-report.md), [editable ten-slide draft](https://chatgpt.com/space/page_ee846e4f0d248191858111fd15fb7ccb) and proposed [speaking plan](team-presentation-handoff.md) prepared.
- [x] Eleven Wiki content pages refreshed and older snapshots labeled historical; final sign-off remains pending.
- [x] UIW-PMD connection and Activity/Analytics inspection recorded in the teammate audit; not confirmation of all Project custom fields.

Execution is Codex-assisted and author-side, not independent teammate acceptance
or human rehearsal. Executed source, evidence publication and historical dirty
recordings retain separate provenance.

## Remaining acceptance and delivery, in order

1. [ ] **#19 / #6 — independent verification:** actual verifier links their successful log with identity, commit, Python/packages, tests and real-data output. The reported existing log remains unlinked; Mia's App Control-blocked attempt is not a pass.
2. [ ] **#14 / #8 — source and data acceptance (#28 configuration complete):** review the full-paper findings and matching preparation stages. Figure 4 gives percentages, not exact counts; do not invent paper counts or the discrepancy's cause. Accept/disclose source, selection, encoding/scaling and unspecified RF-setting limitations.
3. [ ] **#43 — model-document approval:** model owner reviews parameters, interpretation, explanation sampling and limitations against code/source.
4. [ ] **#38 / #13 — contributions:** every member confirms their own dated evidence, review and substitutions, with AI assistance separate. Explain missing estimates honestly and verify actual Project status without inventing historical estimates.
5. [ ] **#30 — presentation agreement:** confirm speakers, deck access, instructor slot and rehearsal time. Export the final coordinator deck to the repository, including the README contribution table and paper/result comparison. One auditor's inability to open Spaces does not establish the draft is absent.
6. [ ] **#40 / #42 / #44 / #12 — rehearsal/delivery:** test live execution and offline playback on the presentation machine. The clean Windows recording is 97.969 seconds, not the historical roughly 109 seconds. Allow a proposed three-minute demo with transitions or disclose a shorter segment. Measure the full talk, setup, Q&A and disconnect within 20 minutes and save actual rehearsal evidence.
7. [ ] **#37 / #10 — final sign-off:** #53/#54 are merged and #28/#41 are closed for completed configuration/results documentation. Reconcile the final report, Wiki, exported slides, contributions and issue evidence; final human sign-off remains pending.
8. [ ] **Repository owner — instructor access:** verify the required cyberknowledge collaborator. The teammate audit reports it absent from the inspected list; no invitation is claimed here.
9. [ ] **Submission owner:** verify Canvas deadline, recording format and required links/files, then submit and save receipt. No submission or instructor acceptance is claimed.

## Per-member immediate handoff

| Member | Next action | Expected evidence |
| --- | --- | --- |
| Nastassja | Coordinate report/deck review and submission checks | Final deck export, #30 confirmation, #38 entry and delivery checklist |
| Kien | Reconcile data acceptance and demonstrate clean run | Stage-specific counts/source hashes and measured demo timing |
| Mia | Review evaluation and practice results section | Matrix/support review and actual speaking time |
| Yassin or agreed substitute | Review source/model documents and practice RF/XAI | #28/#43 acceptance and actual #44 rehearsal evidence |

Tasks can progress in parallel; dependencies control closure. Use existing issues.
Official-archive equivalence and independent-capture generalization remain unresolved.
