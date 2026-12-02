> **Latest Kien-side review:** [Final delegated technical review](kien-final-review-dec1.md) supplies #39 corrections, freshly rehashed #31 data evidence, factual #38 attribution and the #8/#14 limitations recommendation. PR #54 is merged. The recorded clean run had 12 tests; the current suite has 16 passing tests. Actual practice/device/availability fields remain unfilled.

> **December 2:** #39 and #8 are closed. Nastassja accepted the baseline and
> limitations. Mia supplied evaluation-side acceptance and five matching source
> hashes in [#31](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/31#issuecomment-7327961785).
> [Current cues](kien-presentation-current.md): shared **13-slide** deck,
> **Kien slides 4–6, 3:30 total**. A [new clean-clone technical run](../results/kien-dec2-verification/README.md)
> passes 16 tests and the whole pipeline; clone plus execution took 66.155
> seconds here. Human rehearsal/device/availability remain pending. Dated
> December 1 planning details below are historical where superseded.

# Kien's remaining work before Thursday

Presentation: **Thursday December 3, 2026, 3:20 PM, G014**. The team has 20 minutes
for setup, talk/demo, Q&A and disconnect. All final deliverables are due that day.

## Already prepared

- [x] Dataset loading, baseline cleaning and stratified 80/20 splitting are merged.
  Loading #21, cleaning #22 and split #23 are closed.
- [x] Training-only constant selection, labels, feature order and logical-array
  hashes are documented. Data shape is 95,120 train / 23,781 test / 27 features.
- [x] Actual clean-source command recording, metrics, predictions, SHAP/LIME
  provenance and all 12 tests are saved in the [execution record](../results/kien-dec1-verification/README.md).
- [x] Full-paper citations and method limitations are supplied for review in #54.
- [x] [Current speaking cues](kien-presentation-current.md) and Q&A are prepared.
- [x] [UIW-PMD contribution evidence](../results/uiw-pmd-dec1/README.md), JSON export
  and genuine screenshots are saved, including the recorded data-output backup.

These checks establish that artifacts exist. They do not claim that Kien
personally rehearsed or that a different member independently verified the code.

Your authored PRs, commit identity and the shared-issue dashboard discrepancy
are checked in the [contribution map](kien-contribution-map.md).

## What you can finish personally now

1. **Practice the data explanation aloud.** Use slide 4 data (60 seconds),
   slide 5 pipeline (30 seconds), and slide 6 live run (two-minute target)
   in the current cue sheet. Explain why `is_attack`
   is removed, how duplicate filtering works, and why the feature mask fits on
   training rows only. Answer the Q&A without reading a script.
2. **Test the presentation laptop.** Open the recording's `playback.html`, press
   Play and Show complete output, and check the text on the actual display. Open
   the dashboard and backup screenshots. Bring a charger and copy the package
   to storage available without building Wi-Fi. This task needs your actual device.
3. **Time your own part.** Write the real elapsed time below. The recorded full
   Windows pipeline takes 97.969 seconds excluding installation; allow transition
   margin and follow the coordinator's provisional demo plan. A full run cannot
   fit a one-minute slot. A personal practice is useful but is not a team rehearsal.
4. **Review your contribution record.** Check the Kien section in CONTRIBUTIONS.md
   and add your own accurate confirmation to #38. State which work was Codex-assisted;
   do not describe the automated run as your own independent human verification.
5. **Practice the dashboard explanation.** Say that missing estimates produce
   zero story points, and distinguish assigned issues from issue-closure events.

Personal practice record — fill only after doing it:

| Date / device | Speaking time | Demo time / live or playback | Display/backup test | Problems fixed |
| --- | --- | --- | --- | --- |
| Pending | Pending | Pending | Pending | Pending |

Suggested #38 confirmation, after you check the record:

> I reviewed my Kien Nguyen contribution entry and its issue/PR links. My part
> covers loading, cleaning, labels/features, train/test preparation and data
> verification, with separately recorded evaluation/documentation follow-up.
> The final run, source review and handoff updates were Codex-assisted. My actual
> presentation/rehearsal contribution is: [fill in what happened and date].
> Corrections to my entry: [list corrections, or state none after checking].

## Work that still depends on another member

| Open checkpoint | What is missing | Your next useful action |
| --- | --- | --- |
| #31 | Both leads supplied acceptance; Mia's five hashes match the sources | Reconcile against actual comments; this is not independent setup evidence |
| #32 / #19 | Another member's successful setup/data-run evidence | Link their real log if supplied; Mia's blocked import is not a pass |
| #39 | Completed and closed after PR #57 review | Preserve the reviewed source and limitations |
| #40 | Actual display readability and timed human demonstration | Complete the personal device/practice steps above and record results |
| #14 / #8 | #8 accepted/closed; #14 retains independent-verification gate | Preserve source, distribution, IP/scaling and generalization limitations |
| New final-review corrections | Review and merge the small data-document fixes | Preserve the verified baseline and explicit fidelity limits |
| Team presentation | Final deck export, roles, transitions, full timed rehearsal | Send the coordinator your cues and contribution screenshot |

Shared #10/#12 do not mean all their unfinished work belongs to Kien. The team
still needs its final slides in the repo, contribution confirmations, access
checks and course submission. No approval, rehearsal or submission is recorded
merely by preparing this checklist.
