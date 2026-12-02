# Kien's current speaking cues — December 2

Aligned to Nastassja's updated checklist and Speaker guide: **slides 4–6,
target 3:30 total**. These are prepared cues, not a measured human rehearsal.
Use the shared **13-slide** deck; older ten-slide drafts and roles are historical.

## Slide 4 — Data (60-second target)

“My part turns raw traffic into repeatable inputs. We use MQTT-IoT-IDS2020
Bi-flow: summaries of traffic in both directions, with normal traffic and four
attack classes.

“We start with five CSV files and 259,379 rows. Selecting normal traffic from
the normal file and attack traffic from each attack file leaves 157,009 rows.
Removing duplicate feature records leaves 118,901 unique labeled records.
Excluding background normal traffic in attack files is a limitation we disclose.

“We remove IP addresses to reduce endpoint memorization, and remove `is_attack`
because it reveals part of the answer. The target is separate. Our stratified
80/20 split produces 95,120 training rows and 23,781 test rows, with 27 numeric
features. Recorded hashes let us check against the tested files.”

Memory cue: **five files → select → deduplicate → separate answer → split**.
Protocol is also removed; constant-feature selection uses training rows only.

## Slide 5 — Pipeline (30-second target)

“The stages load, clean, split, filter, train and explain the data. Duplicates
are removed before splitting, and the constant-column filter learns from
training data only. We also report a retrospective comparison: always guessing
normal gets 72.34% but misses every attack. The current integrated suite has
16 tests. Now let's run it.”

The majority reference was added **after** the original RF result. A diagram's
box order does not establish experimental chronology. The December 1 recording
had 12 tests; today's integrated recording has 16.

## Slide 6 — Fresh clone and live run (two-minute target)

Prepare Python and the five raw CSVs **outside** the clone before the talk.
Follow [current setup](dataset-demo.md). Install dependencies/download data
before the live allocation.

“This is a fresh source checkout using the prepared Python environment and raw
data stored outside it. The command runs tests, checks data hashes, prepares
the split, trains Random Forest, and generates SHAP and LIME outputs.”

Point to actual output as it appears:

- Tests: report the number actually printed, currently expected **16**.
- Data: **95,120 / 23,781 / 27**, and checksum checks.
- Model: **Accuracy: 99.9411%**, if the actual run reproduces it.
- SHAP/LIME: wait until each actually finishes before announcing success.

“That matches our recorded within-dataset result. It does not establish
accuracy on a different network or capture session. Mia will explain the
results and limits.”

The [December 2 technical check](../results/kien-dec2-verification/README.md)
completed clone plus pipeline in **66.155 seconds** on this computer, excluding
installation. This is an AI-run technical measurement, not a speaking rehearsal.
The earlier December 1 pipeline took 97.969 seconds. Measure the entire sequence
on the presentation device; two minutes is a target, not a guarantee.

Fallback: “The live attempt failed. This is our dated successful recording.”
Open `results/kien-dec2-verification/playback.html`. Its default is **4x playback**;
choose **1x** for real-time duration or disclose acceleration. Preserve the
failed log. Playback is not a successful live run.

## Short answers to practice

| Question | Accurate answer |
| --- | --- |
| Why remove IPs? | Reduce endpoint memorization. This does not prove all shortcuts are removed. |
| Why deduplicate first? | Keep identical feature records out of both partitions. Related traffic from one capture can still span them. |
| Why training-only selection? | Holdout values must not decide which columns are constant. Four removals from 32 raw columns leave 28 candidates; one training-constant column is removed, leaving 27. |
| Why no encoder? | All retained inputs are numeric; categorical identifiers were removed. |
| Why no scaling? | Omitted in this RF baseline and disclosed as a paper-method difference. |
| Is 99.94% a mistake? | Predictions reproduce 23,767 correct and 14 errors out of 23,781. That verifies this holdout score, not deployment performance. |
| Independent traffic? | No: stratified random splitting within available captures. Sparta has one IP pair; a fully pair-disjoint split cannot place Sparta in both partitions. |
| Why no raw data in GitHub? | Raw data is intentionally excluded; download instructions/hashes are provided. Do not claim a licensing prohibition without checking the license. |
| What do hashes prove? | Agreement with recorded files/arrays, not equivalence with an untested official archive. |
| Exact paper reproduction? | No. Disclosed differences include IP/scaling, row selection, distribution and unstated RF settings. RF comparison: Table 2, 99.99%; Table 3 is SVM. |

Prepared cues and author-side runs do not replace your actual rehearsal or
another teammate's verification. Record real device/practice results in
[your checklist](kien-thursday-checklist.md).
