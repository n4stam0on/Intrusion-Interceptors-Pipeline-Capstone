# Kien's delegated final technical review and handoff

December 1, 2026. Kien requested completion of his #39/#31/#38/#30 work and the
#8/#14 method decision. Codex performed this technical review against main
`2b2ac76`, after PRs #53–#56 merged. This records delegated technical work and
planning, not a claim that Kien personally rehearsed, independently executed
the project or supplied an unknown availability window.

## #39 — review result and specific corrections

The documented baseline matches the preparation code and saved verification:
five source files; scenario-based labels; 259,379 raw / 157,009 selected /
118,901 deduplicated records; seed-42 stratified 80/20 partition;
95,120 training / 23,781 test records; 27 numeric features; training-only
constant mask; source/array hashes and explicit source/fidelity limitations.
Dataset-and-Access and Reproduction-Method Wiki pages were also rechecked.

Four corrections are supplied in this review branch:

1. The decision record called the generated label `class`. The implementation
   uses `target`, exported as the separate y arrays. Correct the written name.
2. Dataset/access and decision records still described merged #45/#46 as under
   review and instructed keeping already-closed #20 open. Update those statuses.
3. Replace the documentation's unconditional feature-scaling invariance claim
   with the narrower recorded choice: no scaling in this RF baseline, a deviation
   from the paper, not a promise of numerical identity across implementations.
4. Update Kien's handoff to Nastassja after her model takeover. Distinguish the
   historical clean run's 12 tests from the current review's 16 passing tests.

**Disposition:** technical review completed; specific corrections are provided.
The documented baseline is technically acceptable with these corrections and
the limitations retained. Final-version approval follows review/merge of the
corrections; this is not an independent human approval of Kien's own work.

## #31 — data-owner handoff

The [machine-readable acceptance record](../results/kien-final-review-dec1/data-acceptance-record.json)
contains five freshly rehashed local raw files and all six freshly rehashed
arrays from the actual saved Windows NPZ. They match the committed verifier
baseline. The actual NPZ byte hash also matches its Windows RF metrics.
Preprocessing/verifier source is unchanged from the recorded clean run.

Both committed result bundles pass the existing [artifact consistency audit](../results/kien-final-review-dec1/committed-artifact-checks.json).
They have different recorded NPZ/model byte identities; do not claim those
binaries are interchangeable or that their absence can be checked from JSON.
The primary bundle's actual input use still requires its lead's confirmation.

Canonical class order: **normal, scan_A, scan_sU, sparta, mqtt_bruteforce**.
All 27 feature names and ordered-array hashes are supplied in the acceptance
record. The source/partition checks found no excluded target columns, duplicate
feature overlap or test-fitted constant mask in the checked configuration.
This does not establish the absence of every capture shortcut or new-network
generalization.

**Kien-side disposition:** the identified Windows prepared bundle and its
recorded baseline configuration are ready for acceptance by the model and
evaluation leads. Mia and Nastassja should each state which bundle they used
and confirm their feature/class order and corresponding hashes. Their own
acceptance is not written for them by this record.

## #8/#14 — Kien-side method decision

For Kien's delegated data handoff, **retain the verified baseline and disclose
its differences as limitations**. Do not overwrite it with an unreviewed late
encoding/scaling or balancing experiment. This is the data-side recommendation
and acceptance scope; coordinator/team agreement is still required to close
the shared method-decision issues.

Keep IP removal, omitted Min-Max scaling, deduplication, stratification, seed,
constant removal, uncertain official-archive equivalence and paper Figure 4's
different class proportions explicit. The paper chart gives percentages, not
exact counts. Record omitted steps as not implemented, never as completed.
Any paper-style variant or independent-capture evaluation remains future work.

## #38 — factual contribution confirmation

The Kien contribution entry and [contribution map](kien-contribution-map.md)
were compared with authored merged #5/#16/#46, the separately attributed #48
follow-up, merged #54, recorded outputs, Wiki work and PMD evidence. The factual
implementation/documentation attribution is supported. The November 5 rows
describe overlapping work and must not be added as separate hours or invented
independent runs. Existing historical rows retain their original dates.

Codex-assisted execution, review, documentation and backups are explicitly
included. Yassin/Mia/Nastassja retain their original work credit; Nastassja's
takeover changes remaining responsibility, not historical model authorship.
Kien's actual speaking/rehearsal participation remains unrecorded until it occurs.
This delegated factual confirmation is not a claim that Kien personally read
every entry or completed a human independent-verification requirement.

## #30/#40 — prepared speaking/demo responsibility

Kien's prepared sections follow the current coordinator proposal:

- Slide 3: data selection and preprocessing, about 75 seconds.
- Slide 4: data-verification half, about 30 seconds; hand off to Nastassja.
- Data/pipeline demo operation and transitions: proposed three-minute block.
- Total proposed Kien allocation: **4:45**, subject to team timing agreement.

Use [current Kien cues](kien-presentation-current.md), the clean-run recording,
the UIW-PMD backup and the [personal checklist](kien-thursday-checklist.md).
Backup files and browser playback were tested on this computer. They do not
establish readability on the actual presentation device or a human rehearsal.
Deck connection was attempted again, but the linked Spaces page was unavailable
to this authenticated account; that does not establish Kien's own access.

Availability and presentation laptop were requested; Kien did not supply them.
Record **not yet supplied**, without inventing a schedule or device. Rehearsal
time, actual display readability and final deck access therefore remain open.
