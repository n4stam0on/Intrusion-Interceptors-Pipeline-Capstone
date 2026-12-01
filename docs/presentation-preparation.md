# Presentation outline, speaking notes, and rehearsal plan

Updated December 1, 2026 by Nastassja Monreal (documentation coordination). Supports #9, #12, #30, #37, #38. A 10-slide editable draft now exists. This document is preparation evidence, not rehearsal evidence. [Open the deck](https://chatgpt.com/space/page_ee846e4f0d248191858111fd15fb7ccb). Proposed roles and timing require team agreement. The instructor's required duration takes precedence over this proposed thirteen-minute talk/demo.

The [team presentation handoff](team-presentation-handoff.md) now supplies
four-member cue scripts, exact proposed timing, transitions, Q&A ownership,
confirmation prompts and a blank actual-rehearsal record. It supersedes the
earlier ten-minute budget, not the requirement for actual human rehearsal.

**Model takeover:** Nastassja now covers the remaining RF/SHAP/LIME work and
proposed speaking cues previously allocated to Yassin. Original authorship stays
with Yassin. Use [Nastassja's model handoff](nastassja-model-handoff.md). The
four-member speaking/attendance requirement still needs team/instructor agreement,
and the editable deck's old role notes need updating before export.

## Slide-by-slide outline

| Slide | Content in saved draft | Proposed speaker | Budget |
| --- | --- | --- | --- |
| 1 | Intrusion Interceptors and recorded result | Nastassja | 30 sec |
| 2 | Paper, dataset, representation and Table 2 scope | Nastassja | 45 sec |
| 3 | Data preparation, dimensions and deviations | Kien | 75 sec |
| 4 | Random Forest and data verification | Kien 30 sec, Nastassja 45 sec | 75 sec |
| 5 | Recorded evaluation metrics | Mia | 60 sec |
| 6 | Labeled confusion matrix and 14 errors | Mia | 60 sec |
| 7 | Paper comparison and limits | Mia | 45 sec |
| 8 | SHAP global explanation, 50 selected examples | Nastassja (model takeover) | 60 sec |
| 9 | LIME local error example, record 4864 | Nastassja (model takeover) | 60 sec |
| Demo before 10 | Live command or disclosed saved backup | Kien | 180 sec |
| 10 | Reproducibility, limitations and remaining work | Nastassja | 90 sec |

The proposed talk/demo totals thirteen minutes. Nastassja has 5:30 including the model takeover, Mia 2:45, and Kien 4:45
including the three-minute demo. Yassin's own speaking allocation remains unresolved. Team agreement or
rebalancing remains necessary. Reserve 1 minute setup, 4 minutes Q&A, 1 minute
disconnect and 1 minute contingency within the reported 20-minute slot.
These budgets are not measured rehearsal results.

## Nastassja’s speaking notes

### Opening

“We are Intrusion Interceptors. Our project follows the XMID-MQTT paper using the MQTT-IoT-IDS2020 dataset. We focus on bidirectional flow features and a Random Forest classifier. We compare our recorded result with the Random Forest Bi-flow result in Table 2, and use SHAP and LIME to examine the model’s predictions.”

### Reproduction question

“The paper reports 99.99% accuracy for this Random Forest comparison. Our current run reports 99.9411%. We keep those numbers separate throughout our documentation. Our goal is to explain both the measured performance and the choices that affect how closely our experiment follows the paper.”

### Handoff to Kien

“Kien will explain the five dataset files, how we selected the traffic classes, and how we prepared the training and testing records.”

### Limitations and closing

“Our baseline removes IP fields and does not apply the paper’s IP encoding and Min-Max scaling steps. We document those as deliberate deviations. We also use a random stratified holdout, so the recorded accuracy alone does not show how the model performs on a new network or independent capture session. Our remaining checks include independent execution, final artifact review, and consistent documentation after integration.”

Before presenting, replace the remaining-check sentence with the actual current status. Do not claim all checks passed if evidence is missing.

### If asked about Mia’s test attempt

“Mia checked out the data-verification branch and attempted the tests, but Windows Application Control blocked pandas during import. The same error occurred with a direct pandas import before our project code ran. We recorded that attempt as blocked verification and still require a successful independent run.”

### If asked whether 99.9411% proves reproduction success

“The value is close to the paper’s reported accuracy, but the preprocessing differs and the split may differ. We report the result and those limitations rather than treating numerical closeness as proof of an exact reproduction.”

## Evidence and presentation readiness

- [x] Metrics table and labeled confusion matrix exist from the executed RF run in PR #49 and appear in slides 5–6. Mia should review them.
- [x] SHAP figure and LIME error example with recorded provenance exist in PR #49 and slides 8–9. Model speaker should review them.
- [x] AI-run verifier output, versions, dimensions, and hash comparisons are saved in PR #49. This does not replace independent human review.
- [ ] Independent human tester supplies successful test output and the real-data report. Integrated code now has 12 tests, including the original six preprocessing tests.
- [ ] Each speaker reviews the proposed section and confirms the timing in #30.
- [x] Editable draft deck linked above with evidence and source notes.
- [ ] Reconcile final slide claims with the Wiki after integration and confirm every teammate can open the deck.

## Demonstration run sheet

Use the documented Python 3.12 completion environment and show the checked-out
commit. PRs #45–#54 are merged: the verifier, model, explanations and recorder
are available together on main. The clean Windows recording executed source
6bdf5cb, not its later publication commit.

```bash
git rev-parse HEAD
python --version
python -m pip check
python -m unittest discover -s tests -v
python src/verify_prepared_data.py --input-dir data/raw/kaggle-replication --report results/independent-data-verification.json
```

Expected evidence on current integrated code is twelve passing tests followed by the separate verifier’s PASS with 95,120 train rows, 23,781 test rows, and 27 features. Unit tests use synthetic data and cannot establish those real-data dimensions by themselves. Keep the five raw CSVs outside Git.

The following commands completed in the saved December 1 AI-assisted clean Windows run. A human presenter still needs to rehearse them on the presentation machine:

```bash
python src/preprocess_dataset.py --input-dir data/raw/kaggle-replication --no-csv
python src/train_random_forest.py
python src/explain_shap.py
python src/explain_lime.py
```

Use lowercase `requirements.txt`, which includes `requirements-completion.txt`, for the tested package versions. Raw data, generated model files and LIME HTML remain outside Git. Only load locally generated trusted joblib files.

### Backup procedure

1. Use the committed clean Windows backup in `results/kien-dec1-verification/`.
   Its manifest records eight successful commands in 97.969 seconds excluding
   installation. Test playback on the actual presentation machine.
2. Keep copies of the verifier report, metrics, labeled confusion matrix, and selected explanations.
3. If live execution fails, state the error and show the dated saved evidence as backup output.
4. Do not disable security policies or silently substitute output from another model or dataset.

## Rehearsal checklist

- [ ] Confirm instructor duration and proposed speaking order.
- [ ] Each member practices their section and transitions.
- [ ] Time a complete run including demo loading.
- [ ] Check figure labels and readability at presentation size.
- [ ] Verify paper/team values and percentage-point wording.
- [ ] Test the live workflow and the backup recording on the presentation machine.
- [ ] Record actual rehearsal date, attendees, duration, failures, corrections, and evidence link in #30.

## Contribution confirmation request

Each member should review their entry in CONTRIBUTIONS.md and comment on #38 with: work authored, work reviewed, evidence links, corrections needed, and whether the entry is accurate. A blocked test attempt can count as review effort but must remain separate from a successful verification claim. No confirmations have been supplied by this document.

## Source references

- [Methodology mapping](methodology-map.md)
- [Preprocessing decisions](preprocessing-decisions.md)
- [Environment setup](environment-setup.md)
- [Final audit checklist](README.md)
- [Contribution log](../CONTRIBUTIONS.md)
- [PR #45](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/45)
- [PR #46](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/46)
- [PR #48](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/48)
