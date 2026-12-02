# Nastassja's final preparation and action record

December 2, 2026. This follows the coordinator section of the supplied six-page
"Road to 100%" checklist. This is Codex-assisted preparation, not personal study,
human rehearsal, account access or submission.

## Your seven tasks

| Task | Work completed or available | Remaining evidence |
| --- | --- | --- |
| Ask the instructor about participation | Prepare a neutral request about original contributions, takeover and the every-member rule. Do not assume a waiver. | Send from the authorized UIW account and retain the reply. No email has been sent by this task. |
| Review and select the official deck | The earlier ten-slide draft has an editable dataset diagram and direct speaking text. The supplied checklist names a newer thirteen-slide deck. | Review the actual thirteen-slide file, confirm the official version and update presenter cells after team/instructor confirmation. |
| Export slides into the repository | README links the earlier draft. | Supply the reviewed thirteen-slide PPTX and PDF. No exported file is claimed. |
| Learn the choices and model/XAI material | Direct facts and Q&A below, the model handoff and configuration guide are ready. Current tests and saved artifacts pass. | Read and practice personally. Record actual timing in #44 and acceptance/corrections in #43. |
| Verify instructor collaborator access | The permission endpoint reports read for cyberknowledge. | This alone does not prove an explicit invitation/membership. Verify Settings / Collaborators; invite only with authorized access. |
| Confirm your contribution entry | Original credit and separately disclosed coordinator-requested AI work are preserved. This task audits and updates the follow-up ledger. | Your dated personal confirmation in #38. A technical audit does not state that you personally reviewed it. |
| Submit the final materials | Repository and checklist links are ready. | Check the actual Canvas assignment fields, submit through the authorized account and save the receipt. No submission is claimed. |

## Correct deck and slide numbers

The supplied checklist assigns your opening to slides 1-3, model coverage to
10-11 if required, and closing to 12-13. These describe its new thirteen-slide
deck, not the older ten-slide draft linked from README. Do not mix their scripts
or silently designate the old draft as official.

The PDF also says to edit a Presents cell on slide 11 while its outline puts
contributions on slide 12. Locate the cell in the actual deck instead of guessing.
The source artifact currently requires sign-in to view.

Covering another member's material does not waive the every-member-presents
rule. Preserve Yassin's original implementation credit and distinguish your
follow-up work. Actual roles and rehearsal timing require team confirmation.

## Technical check actually performed

Source: `3106421e2462877477b58c8de5765f116e2029cf`, clean before this documentation
edit. Source, tests, scripts and completion dependencies are unchanged from
reviewed #56 source `2b2ac7644d3b2879727659996a5d284acd10dd56`.

| Actual command | Observed result |
| --- | --- |
| `python -m unittest discover -s tests -v` | 16 tests, OK, 6.392 seconds |
| `python scripts/verify_committed_model_evidence.py` | PASS for primary saved results |
| `python scripts/verify_committed_model_evidence.py --results-dir results/kien-dec1-verification` | PASS for Windows saved results, disclosing CRLF/LF metrics conversion |

These Codex-assisted checks use the existing isolated completion environment.
The checker reads saved predictions/configuration. It does not train a new
model, load omitted model/NPZ binaries or establish independent teammate
verification. No new full pipeline run is claimed. The clean Windows recording
still describes its own executed source, 12 tests and 97.969 seconds excluding
installation.

## Direct opening

"We compare our Random Forest result on MQTT-IoT-IDS2020 Bi-flow with the
99.99% accuracy reported in XMID-MQTT Table 2. Our recorded test accuracy is
99.9411%, using an 80/20 split and documented differences from the paper."

## Every choice we had to make

| Choice | Direct explanation |
| --- | --- |
| Working source | Five team-selected Kaggle mirror Bi-flow CSVs. Hashes identify the tested files; official-archive equivalence remains unverified. |
| Labels | Keep normal records from the normal scenario and attack records from four attack scenarios. Store the target separately as y. |
| Records | 259,379 raw, 157,009 selected, 118,901 after duplicate removal. |
| Exclusions | Remove ip_src, ip_dst, proto and is_attack from model inputs. The target never enters X. |
| Duplicates | Remove within-class duplicate feature vectors before splitting. Reject cross-class identical-vector conflicts. |
| Split | Stratified 80/20, seed 42: 95,120 train, 23,781 test. Random stratification/seed are team choices. |
| Constant features | Learn the constant-column mask on training only and apply it to test. Keep 27 features. |
| Paper deviations | Remove IPs and omit Min-Max scaling rather than implementing the paper's stated transforms. |
| Forest | 100 trees, seed 42, n_jobs=-1 and recorded sklearn defaults. No numerical RF tuning recipe was found in the supplied full-paper review. |
| Majority reference | Predict normal: 72.3351% accuracy, zero attack recall. We added it after RF, so it is retrospective. |

Nastassja already accepted Kien's recommendation to retain this verified
baseline and disclose differences (#8). Her acceptance of the already-reviewed
bundle is in #31. Do not ask her to choose it again. Mia's evaluation-side
confirmation and independent successful verification remain separate.

## Model/XAI Q&A

**Why 50 SHAP records?**
We chose a bounded explanation sample: ten seeded test examples per true class.
This gives class coverage with less computation than explaining the full
holdout. It is a team choice, not a paper requirement or a measured claim that
more records could not run.

**What does SHAP show?**
Mean absolute attributions across those 50 records and five output classes.
Backward bytes rank highest, then forward bytes and backward maximum packet
length. Balanced sampling differs from population weighting. Attribution does
not establish attack causation.

**Why didn't we tune RF to match the paper?**
We chose a fixed documented baseline. The paper review found no numeric
tree-count/depth/seed/tuning recipe to match. We did not perform an independent
tuning study. Selecting parameters from this test score would require a proper
validation design rather than reusing holdout feedback.

**What does LIME explain?**
A local surrogate for the predicted class, using training background, seed 42,
1,000 perturbations and ten features. Cases include the first correct per
class and first error. Index 4864 is MQTT brute force predicted normal.
Positive weights support predicted normal locally; they do not prove it correct.

**Is this an exact reproduction?**
No. The gap is about 0.0489 percentage points below 99.99%. Preprocessing,
source/population and split differences limit the comparison. Normal traffic
is 37.31% in the paper figure and 72.34% in our prepared records.

**Which errors matter?**
Nine brute-force records were predicted normal and five normal records as
brute force: 14 errors among 23,781 test records. A SOC would care about missed
attacks, but this experiment does not measure production SOC performance.

**What would help settle the gap?**
Fix raw files and partition membership, then compare the baseline with a
specified IP-encoding/scaling variant. Fit transforms on training only.
Hypothesis: scaling may affect tree decisions little; encoded identifiers may
change shortcut reliance. This experiment has not run. Independent labeled
traffic is needed for a separate new-network generalization test.

## Personal confirmation template

After personally checking [CONTRIBUTIONS.md](../CONTRIBUTIONS.md), post on #38
only if accurate:

```text
I reviewed my contribution entry and its issue/PR links. My work covers
documentation and coordination, plus the remaining model/XAI completion and
review I took over on December 1. Yassin retains original implementation
credit. Coordinator-requested AI assistance is separately disclosed in
CONTRIBUTIONS.md. Corrections: [none, or specify]. Actual rehearsal and
presentation: [pending, or provide genuine date and evidence].
```

Do not copy reviewed/none before checking the record. This template is not an
attestation posted on Nastassja's behalf.

## Sources and exact next actions

- [Model handoff](nastassja-model-handoff.md)
- [Model configuration](model-and-explainability.md)
- [Technical model review](model-review-dec1.md)
- [Final report](final-reproduction-report.md)
- [Paper source review](paper-parameter-review.md)
- [Kien's source/array handoff](kien-final-review-dec1.md)
- [RF metrics](../results/random_forest/metrics.json)
- [SHAP configuration](../results/shap/run_config.json)
- [LIME configuration](../results/lime/run_config.json)

| Personal evidence | Status |
| --- | --- |
| Official thirteen-slide file/revision | Pending actual deck access and approval |
| Instructor participation response | Pending |
| Confirmed presenters/sections | Pending |
| Measured rehearsal time | Pending actual rehearsal |
| Presentation-device readability | Pending actual device check |
| Explicit instructor collaborator status | Pending verification |
| Canvas receipt | Pending actual submission |
