# Team speaking plan and rehearsal handoff

Prepared December 1 for #30, #12 and #44. This is a **proposed** speaking plan,
not confirmed assignments or rehearsal evidence. The instructor's required
duration overrides this plan. Each member must present and understand their own
work. Any substitution requires agreement and accurate contribution attribution.

**December 1 takeover:** Nastassja has taken over the remaining model/XAI work.
Original implementation credit remains Yassin's. See [takeover cues and technical
review](nastassja-model-handoff.md). This changes proposed coverage, not evidence
of personal review or attendance. Yassin's own speaking requirement still needs
team/instructor resolution; no absence or waiver is assumed. The existing deck's
role notes need matching updates before final export.

[Editable 10-slide draft](https://chatgpt.com/space/page_ee846e4f0d248191858111fd15fb7ccb)

## Proposed 13-minute run — awaiting agreement and rehearsal

This preserves the ten-slide deck and reserves three minutes for demo/transitions.
Nastassja has 5:30 including model/XAI coverage, Mia 2:45, and Kien 4:45 including
the demo. Yassin's own speaking allocation remains unresolved.
This is not equal speaking time and requires agreement or rebalancing. The clean
Windows command recording took 97.969 seconds excluding installation; the older
#51 recording took 37.379 seconds on a different source/machine. Neither is a
human rehearsal.

| Clock | Slide / segment | Proposed speaker | Budget |
| --- | --- | --- | --- |
| 0:00–0:30 | 1: Opening | Nastassja | 30 sec |
| 0:30–1:15 | 2: Experiment scope | Nastassja | 45 sec |
| 1:15–2:30 | 3: Dataset and preparation | Kien | 75 sec |
| 2:30–3:00 | 4: Data verification half | Kien | 30 sec |
| 3:00–3:45 | 4: RF configuration half | Nastassja (model takeover) | 45 sec |
| 3:45–4:45 | 5: Evaluation metrics | Mia | 60 sec |
| 4:45–5:45 | 6: Confusion matrix | Mia | 60 sec |
| 5:45–6:30 | 7: Paper comparison | Mia | 45 sec |
| 6:30–7:30 | 8: SHAP | Nastassja (model takeover) | 60 sec |
| 7:30–8:30 | 9: LIME | Nastassja (model takeover) | 60 sec |
| 8:30–11:30 | Live command / disclosed backup | Kien | 180 sec |
| 11:30–13:00 | 10: Limits, reproducibility and closing | Nastassja | 90 sec |

The instructor announcement assigns 20 minutes including setup, Q&A and
disconnect. The proposed 13-minute talk/demo leaves 1 minute setup, 4 minutes
Q&A, 1 minute disconnect and 1 minute contingency. The clean Windows run is
about 98 seconds; the earlier roughly 109-second run is historical. If the live
machine is slower, agree on a shorter explicitly disclosed segment with the
full recording as backup. Rebalance with the coordinator and measure the
actual human run.
The demonstration is a presentation role, not an attribution of model authorship
to Kien. The contribution log continues to credit the original work separately.

## Speaker cue scripts

Use these as cues rather than memorizing claims you cannot explain. Pause to
point to the relevant table or figure. Recheck all status statements immediately
before presenting. Do not claim a teammate verified, approved or rehearsed
anything unless the evidence is available.

### Nastassja: slides 1–2 and 10

**Opening:** “We are Intrusion Interceptors. We rebuilt a Random Forest pipeline
for MQTT intrusion detection using bidirectional flow records from
MQTT-IoT-IDS2020. Our recorded test accuracy is 99.9411%. We will explain the
data preparation, show the errors behind that score, and demonstrate how SHAP
and LIME help us inspect the model.”

**Scope:** “XMID-MQTT is the paper, MQTT-IoT-IDS2020 is the dataset, and Bi-flow
is the feature representation. Our classifier is Random Forest. Our selected
paper comparison is the 99.99% Random Forest Bi-flow result in Table 2. We do
not compare the RF model with the 99.16% Linear SVM result in Table 3. We also
separate documented paper steps from our implementation choices.”

**Transition:** “Kien will show how the selected flow files become a repeatable
training and test split.”

**Closing:** “The committed predictions, metrics and labeled confusion matrix
support the reported score. The run configurations connect explanations to the
model and input data. The repository also separates original team contributions
from AI-assisted completion and execution checks.

“We do not claim an identical reproduction of the paper's pipeline. We removed
IP fields and omitted Min-Max scaling. We document those differences instead
of presenting them as paper requirements. Paper Figure 4 also shows different class proportions from our prepared data.
We also used a random stratified
holdout, which cannot establish performance on a new network or capture session.

“A useful next fidelity experiment would hold the partition fixed and compare
our baseline with a separately specified encoding/scaling configuration, fitting
any learned transforms on training data only. That could test whether these
choices affect the gap, but it does not guarantee the paper's score. A separate
generalization test would require independent labeled traffic covering the
classes. Neither experiment is a result we have already obtained.”

### Kien: slide 3, first half of slide 4 and demo

**Dataset:** “We use five Bi-flow scenario files: normal, scan_A, scan_sU, sparta
and mqtt_bruteforce. We select normal rows from the normal file and attack rows
from each attack scenario. We remove the binary selection label before training
so the answer cannot become an input feature.

“Our preparation removes IP identifiers and protocol, removes duplicate feature
vectors within each class before splitting, and creates a stratified 80/20 split
with seed 42. The final split contains 95,120 training rows and 23,781 test rows,
with 27 features. We select constant features using training rows only and apply
the same removal to the test set. That prevents test-only variation from deciding
which features the model gets.”

**Verification:** “The verifier checks the five source hashes and rebuilds the
prepared arrays twice. It records class order, feature names and logical hashes.
Synthetic unit tests check behaviors such as invalid-label rejection, but those
tests alone do not establish the real-data row counts.”

**Transition:** “Nastassja will explain the model we trained on that fixed split.”

**Demo:** “This command reruns the checks and pipeline and saves new output
without replacing the committed evidence. I am showing [the live run / a dated
saved AI-run backup]. The expected RF result is 23,767 correct predictions and
14 errors. The recording includes its source revision, environment and exit
codes.” Choose the bracketed phrase truthfully. Explain any live failure before
switching to backup. Do not read the absolute workspace paths aloud.

### Nastassja's takeover: second half of slide 4 and slides 8–9

Original implementation: Yassin. Remaining review/demonstration coverage: Nastassja.

**Model:** “The implementation uses a RandomForestClassifier with 100 trees,
random_state 42 and n_jobs minus one. Other effective settings are recorded in
the model metrics. These are implementation settings. We do not attribute a
parameter to the paper without a source citation. The model fits training data
only and generates predictions and probabilities for the fixed holdout.”

**SHAP:** “We use TreeExplainer for the fitted tree ensemble. The displayed
global chart uses 50 test records, ten per true class selected with seed 42.
It averages the magnitude of the model's feature attributions. Backward bytes
has the largest recorded average importance in this subset, followed by forward
bytes and backward maximum packet length.

“This is a balanced explanation sample, not the full population distribution.
The class-specific table separates the five model outputs over those same
records. These attributions describe this model's behavior. They do not show
that a feature causes an attack.”

**LIME:** “LIME explains individual predicted classes using local surrogate
models. We selected the first correct example from each class and the first
error, so the examples are deterministic rather than a representative sample.
Each local explanation uses 1,000 perturbations and ten features.

“For record 4864, the true class is MQTT brute force and the model predicted
normal. The displayed positive weights support the predicted normal class in
that local explanation. They are not global importance scores. Correlated
features or unrealistic perturbations can affect the explanation, and a fixed
seed does not establish stability or causal validity.”

### Mia: slides 5–7

**Metrics:** “The RF correctly classified 23,767 out of 23,781 test records,
which is 99.941129% accuracy. We also show macro precision, recall and F1 so the
majority normal class does not hide errors in smaller classes. Macro averaging
gives each class equal weight, while weighted averages use class support.”

**Matrix:** “Rows are actual classes and columns are predictions. The same
class order appears on both axes. All 14 errors occur between normal and MQTT
brute-force traffic: five normal records were predicted as brute force, and
nine brute-force records were predicted as normal. The scan_A, scan_sU and
sparta classes have no errors in this holdout. That does not guarantee perfect
performance on independent traffic.”

**Comparison:** “The paper reports 99.99% for the selected Random Forest
Bi-flow comparison. Our recorded score is about 0.0489 percentage points lower.
Closeness alone does not prove identical reproduction because preprocessing,
the partition and software environment may differ.

“The separate training-majority reference predicts normal for every record and
scores 72.335057%, with zero attack recall. We added it after seeing the RF
result, so we explicitly label it retrospective. We do not describe it as an
experiment that happened before the RF.”

**Transition:** “Nastassja will now explain the global feature ranking and one
local prediction error.”

## Rehearsal actions and confirmation

- [ ] Every speaker confirms they can open the deck and read the figures.
- [ ] Each member confirms the proposed sections or requests a specific change.
- [ ] Confirm the instructor's duration and whether Q&A counts toward it.
- [ ] Choose a real rehearsal time, presentation machine and demo operator.
- [ ] Run once without interruptions, measuring actual time per segment.
- [ ] Check the model configuration, paper/team values, matrix axes and limits.
- [ ] Test live execution and the offline backup on the presentation machine.
- [ ] Save the actual rehearsal record below and link it in #30/#44.

### Copyable confirmation for issue #30

```text
Name:
Sections accepted / changes requested:
Deck opens and figures readable: yes/no
Availability for rehearsal (Central time):
Demo machine/operator confirmed:
Questions or missing evidence:
```

### Actual rehearsal record — leave blank until performed

```text
Date/time and time zone:
Attendees:
Source commit and dependency file:
Presentation machine and Python version:
Live or backup demo used:
Actual segment durations:
Actual total duration, excluding/including Q&A:
Failures or confusing points:
Corrections and responsible owner:
Recording/evidence link:
Follow-up rehearsal needed:
```

## Q&A ownership

| Question | First responder | Key boundary |
| --- | --- | --- |
| Why these files, labels and split? | Kien | Mirror hashes do not establish official-archive equivalence. |
| Why 100 trees or seed 42? | Nastassja (model takeover) | Implementation settings unless a precise paper citation establishes otherwise. |
| Why isn't accuracy enough? | Mia | Show supports, macro metrics and the 14 errors. |
| Did we match the paper exactly? | Nastassja, with Kien | Describe the documented deviations and holdout limitations. |
| Why trust SHAP/LIME? | Nastassja (model takeover) | Trace to the model/data and explain sampling/local-surrogate limits. |
| Who performed each task? | Each member for their work | Original authorship, AI assistance and review are separate. |

Technical sources: docs/model-and-explainability.md, docs/preprocessing-decisions.md,
results/random_forest/, results/reference_baseline/, results/shap/ and results/lime/.
PR #51's demo runner is merged. The later clean Windows recording and filename
fix are in PR #54, pending review/integration before use on main.
