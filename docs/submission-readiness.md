# Thursday submission readiness

Target: Thursday, December 3, 2026. Updated December 1. Check only with linked evidence. Proposed responsibilities follow existing roles and require team confirmation.

## Completed evidence

- [x] RF rerun with durable predictions, per-class metrics and labeled confusion matrix in [PR #49](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/49).
- [x] Full-data verifier matches the five source hashes and six logical-data hashes.
- [x] SHAP/LIME rerun with recorded input/model provenance.
- [x] Ten synthetic tests pass locally and the GitHub Actions synthetic-test job succeeds on run 46688992770.
- [x] [Editable 10-slide draft](https://chatgpt.com/space/page_ee846e4f0d248191858111fd15fb7ccb) includes speaker notes and actual outputs.
- [x] Documentation index and presentation run sheet reflect this evidence.

These are AI-assisted execution/documentation records. No PR merge, formal approval, teammate confirmation, rehearsal, or final-main execution is implied.

## Ordered remaining checklist

1. [ ] Independent reviewer: run the tests and real-data verifier successfully on an approved environment. Attach commit, versions and output. A Windows App Control-blocked attempt is not a pass.
2. [ ] Kien + model reviewer: review #46 preprocessing against #49's exact copied version and reconcile #45/#49 overlaps before integration. #49 currently targets #45's branch.
3. [ ] Mia: review #49 predictions, class order, supports and 14-error matrix. Update #48's historical missing-matrix note and retain its majority reference as retrospective.
4. [ ] Authorized maintainer: choose and carry out the reviewed integration sequence. Recheck mergeability and target branches at that time. Do not merge a stacked PR without understanding its base.
5. [ ] Independent reviewer: run the entire integrated pipeline at the final commit. Preserve versions, verifier report, metrics and explanation hashes.
6. [ ] Nastassja + another documentation reviewer: reconcile #47 with final code, README, Wiki and report. Retain mirror-provenance and preprocessing limitations.
7. [ ] Every member: confirm contribution evidence in #38. Do not attribute AI execution as a teammate's independent run.
8. [ ] Team: confirm slide access, speaking roles and instructor-required duration. Rehearse the full presentation, including demo and transitions.
9. [ ] Demo presenter: record a backup, test it on the presentation machine, and keep saved matrix/metrics/explanations available.
10. [ ] Submission owner: verify instructor-required files and links, inspect the final submission, and submit through the required course location.

## Per-member immediate handoff

| Member | Next action | Evidence |
| --- | --- | --- |
| Nastassja | Coordinate final documentation review, confirm slide roles, rehearse opening/closing | Reviewed #47, final Wiki/report links, rehearsal log |
| Kien | Review preprocessing integration and help independent verifier run | Exact final commit and hash report |
| Mia | Validate metrics/matrix against predictions and reconcile #48 | Per-class totals, error counts, reviewed evaluation |
| Yassin or explicitly agreed substitute | Review RF/SHAP/LIME provenance and rehearse model/demo | Final-model outputs and demo recording |

If a substitute takes a task, record the actual author/reviewer and preserve previous contributions. Official-archive equivalence remains unverified, so retain the stated Kaggle mirror limitation unless evidence resolves it.
