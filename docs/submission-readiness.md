# Thursday submission readiness

Updated December 1, 2026. Presentation: **Thursday December 3, 3:20 PM, G014**.
All final deliverables are due December 3. The entire slot is **20 minutes**,
including setup, presentation, Q&A and disconnect. No rehearsal is claimed here.

## Completed technical evidence

- [x] PRs #46, #49/#45, #48, #47 and #50–#52 merged; old integration-order instructions are historical.
- [x] Twelve tests pass on integrated source `1791a8d` in the fresh Windows environment.
- [x] Data rebuild gives 95,120 training / 23,781 testing / 27 features and all six logical hashes match the saved baseline.
- [x] RF produces 99.941129%, 23,767 correct and 14 errors; predictions, labeled matrix and per-class metrics are saved.
- [x] SHAP and LIME execute with matching data/model/metrics provenance.
- [x] Full supplied PDF checked; [paper citations and Figure 4 distribution discrepancy](paper-parameter-review.md) documented.
- [x] [Current reproduction report](reproduction-report.md), [execution record](../results/kien-dec1-verification/README.md), and offline command playback prepared.
- [x] Official UIW-PMD connected without a token; Activity and Analytics inspected.

All execution above is Codex-assisted author-side evidence. A saved automated
run is not independent teammate acceptance or a human presentation rehearsal.

## Remaining acceptance and delivery

1. [ ] Actual independent verifier attaches their successful log to #19: commit, Python/packages, tests and 95,120/23,781/27 output. The coordinator reports this occurred; the log is not yet linked. Mia's Windows-blocked import is not a pass.
2. [ ] Reviewer reviews the new final-audit/report changes before merging. Preserve original member authorship and AI disclosure.
3. [ ] Team accepts and presents the source, class-distribution, preprocessing and unspecified-RF-setting limitations; do not claim identical paper reproduction.
4. [ ] Coordinator exports the final team deck into the repository. The linked Spaces draft was unavailable to the connected account during this audit. Include the README contribution table and paper/result comparison on slides.
5. [ ] Clean-checkout command recording is saved; demo presenter still tests playback/live execution on the presentation machine. The current Windows complete run takes about 109 seconds excluding installation; a one-minute slot is insufficient.
6. [ ] All four members rehearse their parts with a timer, transitions, setup, Q&A and disconnect. Keep the total under 20 minutes.
7. [ ] Members confirm their own contribution entries in #38. Explain UIW-PMD's missing estimates and attribution limitations honestly; verify actual Project statuses separately.
8. [ ] Repository owner verifies the course-required `cyberknowledge` collaborator. It was absent from the inspected collaborator list; no access was granted by this audit.
9. [ ] Submission owner checks Wiki, repository, actual Project board and presentation artifacts, then records the required course submission receipt before December 3.

For chat-derived decisions, specific responsibilities and dashboard observations,
see [final audit](final-audit-dec1.md). No new issues are needed to finish these
existing checkpoints. Official-archive equivalence remains unresolved.
