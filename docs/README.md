> **Current December 1 checkpoint:** [Final audit](final-audit-dec1.md), [reproduction report](reproduction-report.md), [full-paper citations](paper-parameter-review.md), [12-test end-to-end evidence](../results/kien-dec1-verification/README.md), and [submission checklist](submission-readiness.md) supersede historical pending-merge notes below.

# Project Documentation

Owner: Nastassja Monreal — Documentation Lead. Supports #6, #8, #10, #13, #19, #20, #29, #37, and #38.

For the ordered team handoff, use [Thursday submission readiness](submission-readiness.md).

## Source-of-truth index

| Document | Purpose | Status |
| --- | --- | --- |
| [Dataset and access](dataset-and-access.md) | Official source, five Bi-flow files, local locations, replication checksums | Documented; official archive equivalence remains pending |
| [Dataset verification](dataset-verification.md) | Inspection evidence and dataset inventory | Recorded baseline evidence |
| [Environment setup](environment-setup.md) | Python environments, installation, tests, real-data verification, troubleshooting | Documented; successful independent clean-checkout run pending |
| [Preprocessing](preprocessing.md) | Data preparation and split implementation | PR #46 merged and preserved in #45/#49 |
| [Preprocessing decisions](preprocessing-decisions.md) | Paper requirements versus team choices | Documented; final team sign-off pending |
| [Methodology map](methodology-map.md) | Paper-to-code and paper-to-result mapping | Current branches mapped; final integrated audit pending |
| [Contribution log](../CONTRIBUTIONS.md) | Evidence for all four members, authorship and review separated | Interim audit; team confirmations pending |

## Documentation audit — December 1, 2026

The approved scope is XMID-MQTT / MQTT-IoT-IDS2020 / Bi-flow / Random Forest / Table 2 / SHAP and LIME. The paper comparison is **99.99%**; the team result under review is **99.9411%** (23,767 correct out of 23,781). These are separate results, differing by approximately **0.0489 percentage points**. The Linear SVM value is not the RF comparison.

The baseline uses 95,120 training records, 23,781 test records, 27 features, stratified 80/20 splitting, and seed 42. IP removal and omitted Min-Max scaling are documented deviations, not paper requirements. Random holdout performance does not establish independent-session or new-network generalization.

### Evidence by branch

- [PR #45](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/45): Random Forest, SHAP/LIME, reproducibility and sensitivity evidence.
- [PR #46](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/46): training-only constant selection, six synthetic-fixture tests, real-data rebuild/hash verifier.
- [PR #47](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/47): coordinated documentation.
- [PR #48](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/48): Mia's class-balance dashboard, evaluation plan, and baseline document, plus Kien's separately attributed retrospective reference. Merged December 1.

### December 1 completion evidence

- [PR #49](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/49) is a stacked follow-up to #45. It includes the exact #46 preprocessing/verifier implementation with attribution, durable RF predictions, a labeled confusion-matrix CSV/PNG, per-class metrics, and SHAP/LIME provenance checks.
- The AI-assisted full-data run matched all five recorded source hashes and all six logical-data hashes. The RF rerun produced 23,767 correct predictions and 14 errors on 23,781 examples (99.941129%).
- The completion environment passed 10 synthetic regression tests. GitHub Actions also passed the synthetic-test job on [run 46688992770](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/actions/runs/46688992770). Neither result is an independent human acceptance record or a final-main validation.
- Tested versions are pinned in `requirements-completion.txt` on the completion branch. See its [run record](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/blob/nastassja/model-completion/docs/model-completion.md).
- [Editable presentation draft](https://chatgpt.com/space/page_ee846e4f0d248191858111fd15fb7ccb): 10 slides with source notes, proposed speaking roles, saved results, and limitations. Team must confirm access and rehearse.
- PRs #46, #49/#45 and #48 are merged. At main commit `4f3d5a7`, all ten tests and the full-data verifier passed. The #48 merge preserves those implementation files. Recheck the final integrated commit after the documentation merge.
- The coordinator reports that a teammate completed verification. Link that teammate's dated successful-run evidence rather than treating AI execution as a human attestation.

### Blocking and remaining checks

- [ ] Successful independent unit-test run and real-data verifier report; compare logical hashes with the recorded baseline. Mia’s App Control-blocked attempt is evidence of review effort only.
- [x] Record the tested Python 3.12.14 completion environment and pin dependencies in PR #49. Final integrated clean-checkout instructions still need checking. Do not bypass security policies.
- [x] Integrate #46 and #49/#45 while preserving the exact verified preprocessing. Ten tests and the full-data verifier pass on main. Final complete model/demo run remains a separate gate.
- [x] Reconcile #48 metrics/class counts and missing-matrix note against the saved model outputs.
- [x] Save a labeled confusion-matrix CSV/PNG from actual predictions in PR #49. PR #48's earlier missing-artifact note is historical and should be reconciled during integration.
- [x] Confirm PR #49 SHAP/LIME outputs originate from its recorded RF model and feature order using hash checks and saved run configs. Repeat this check after integration.
- [x] Resolve CONTRIBUTIONS.md overlap while preserving every member's evidence and separating AI-run work from teammate attestations.
- [ ] Verify official archive equivalence, or retain the explicit provenance limitation.
- [ ] Recheck every Wiki page, README, issue, final report, and slide after integration. Historical references must be labeled rather than silently interpreted as current instructions.
- [ ] Obtain team sign-off on documented preprocessing deviations.
- [ ] Link final slides, speaking contributions, demo recording/backup, and rehearsal evidence.
- [ ] Obtain each member’s contribution confirmation in #38.

## Completion rules

A checked documentation task means the written material exists; it does not mean the code was independently executed, merged, or approved. Keep #19 open for successful independent setup evidence, #20/#29 open for final implementation reconciliation, and #37/#38 open for the final repository/Wiki and contribution audits.

This is an interim repository-document review, not a claim that the final Wiki, proposal, presentation, or all code paths have been verified.
