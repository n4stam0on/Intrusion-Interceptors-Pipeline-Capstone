# Final capstone handoff — December 1, 2026

This audit reconciles current GitHub evidence with project decisions in the
accessible text history of both Discord groups: **Intrusion Interceptors**
(September 1–November 17) and **mia gonzalez, VoltiMura** (November 5–December 1).
Both conversations were read back to their creation notices. Incidental images
and attachments were not all opened. Private chat transcripts are not published.

## Decisions that still apply

- Follow the approved RF / Bi-flow / Table 2 / 99.99% experiment, with SHAP/LIME.
- Use existing issues. The coordinator paused adding more issues September 17.
- Put new changes on a branch and obtain review before main, per the October 13
  pinned workflow. PRs #45–#52 are now merged; their old merge-order instructions
  are historical.
- Preserve individual authorship. AI-assisted execution is not a teammate's
  independent verification or a human rehearsal.
- The coordinator is finalizing the team deck. Each owner should finish their
  assigned checkpoints and provide linked evidence, rather than create a
  competing presentation.

## Verified technical completion

The [December 1 execution evidence](../results/kien-dec1-verification/README.md)
records 12 passing tests, repeatable 95,120/23,781/27 preparation, all six logical
hashes matching the saved baseline, RF 99.941129% with 14 errors, and successful
SHAP/LIME generation tied to the same model and data. Windows checkout exposed a case collision: main tracked both `Requirements.txt`
and `requirements.txt`. The new review branch removes the obsolete uppercase
file, keeping the existing lowercase completion pins. The initial manifest
reports that checkout as dirty; the subsequent clean-worktree run at `6bdf5cb` passed all eight commands in
97.969 seconds. Its final recorder manifest and RF metrics report a clean
working tree; the initial historical manifest reports a dirty checkout.
All execution is author-side and AI-assisted.

Loading, cleaning, splitting and model handoff implementations are merged.
The [full-paper review](paper-parameter-review.md) now supplies exact page
references and identifies the additional Figure 4 class-distribution mismatch.

The coordinator's PR #53 supplies the [canonical consolidated report](final-reproduction-report.md).
PR #54 is stacked on that branch and adds the clean Windows run, source review
and final tracking updates, preserving her report ownership and commit history.

## Remaining work and responsible roles

| Remaining action | Suggested owner | Completion evidence |
| --- | --- | --- |
| Attach the successful teammate run reported by the coordinator | Person who actually executed it | #19 comment with commit, Python/packages, tests and verifier output; otherwise execute a new authorized run |
| Review the current paper findings and disclose all deviations | Nastassja, Yassin, Mia and Kien | Final report/deck keeps 99.99 vs 99.9411%, missing RF recipe, distribution and source limitations |
| Export the final coordinator deck into the repository | Nastassja / agreed presenter | Actual PPTX/PDF or other usable deck artifact in repo, with contribution table and comparison table |
| Test the saved command recording and presentation equipment | Demo presenter | Playback works offline on the presentation machine; use a genuinely clean-checkout run for the rubric |
| Rehearse all four speaking parts and transitions | All members | Actual timed rehearsal, including setup, Q&A and disconnect |
| Confirm contribution entries and close final human acceptance gates | All members / coordinator | Each member's own #38 confirmation; issue evidence and board status match reality |
| Reconcile UIW-PMD with the actual board and contributions | Coordinator + members | Activity/progress demonstrated; explain missing story-point estimates without inventing historical estimates |
| Verify required instructor access and course submission | Repository owner / submission owner | Check `cyberknowledge` access requirement and Canvas deliverable receipt before deadline |

No successful independent teammate output was located in the two chats. Mia's
Windows App Control-blocked pandas import remains a blocked attempt. The
coordinator's statement that verification occurred needs its existing log linked;
this audit does not overrule or fabricate that log. The unrelated forensic-tool
discussion is not project verification.

## Presentation deadline and budget

The instructor announcement supplied December 1 assigns **Thursday December 3,
3:20 PM, G014**. All final deliverables are due December 3. The **20-minute slot
includes setup, presentation, Q&A and disconnect**. A workable proposed budget
is 1 minute setup + 13 minutes talk/demo + 4 minutes Q&A + 1 minute disconnect
+ 1 minute contingency. This is not a rehearsed time.

The [presentation rubric](https://uiwcyber.github.io/cis3370-public/capstone/capstone-presentation-rubric.html)
weights live reproduction 40%, honest reproduction 30%, and delivery/Q&A 30%.
It requires a clean-checkout recording in the repository, a baseline, the
paper/result comparison, unstated choices, a gap-resolving next experiment and
the README contribution table on a slide. The majority reference was added
retrospectively; do not claim it was run before RF.

## UIW-PMD observation

The official `UIWCyber/UIW-PMD` dashboard was connected to this repository
without an access token and inspected in Activity and Analytics on December 1,
12:41 PM Central. It displayed 42 issues, 20 closed, 22 open, 106 commits and
**42 unestimated issues / zero total story points**. Snapshot counts will change
after issue updates. Kien showed 28 commits; commit/merge counts reflect Git
history and dashboard attribution, not an agreed measure of effort or grade.
Activity's closure-event counts differ from Analytics' assigned-issue counts.
Wiki/offline work and AI assistance also require explanation.

The dashboard's public-repository view does not establish that it loaded GitHub
Projects v2 custom statuses or sizing. The CLI could not access the Project
because its token lacks `read:project`. The actual Project was subsequently
inspected through GitHub in the browser: Story Points cells were blank, and
#22/#23 were set to Done based on their merged implementation and passing
evidence. Mia's already-closed #24 had a stale In Progress status and was
corrected to Done. These browser updates are distinct from the read-only PMD. Do not backdate or
invent estimates to alter grading evidence.

The coordinator's linked Spaces deck could not be opened with the connected
account in this audit. Its existence as a draft is recorded, but final access,
deck export and slide integration remain unverified.
