# December 2 handoff after both group discussions

The accepted task is an honest paper reproduction with the documented Bi-flow
RF baseline. Keep it unchanged. Nastassja accepted the disclosed differences
as limitations; #8/#39 are closed. Mia supplied evaluation-side acceptance and
five SHA-256 values in [#31](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/issues/31#issuecomment-7327961785).
All five match the recorded sources, ignoring hex letter case. This is actual
lead acceptance, not a successful independent Python run.

## What the accuracy discussion establishes

Mia's audit raises real generalization concerns. Those do not by themselves
establish that RF was fit on holdout data. Source/tests check answer-column
exclusion, duplicate separation and training-only constant selection. Saved
predictions reproduce 99.9411%. These are specific checks, not a universal
absence-of-leakage guarantee.

Same-capture random splitting, one Sparta IP pair, four MQTT brute-force pairs,
excluded attack-file background normal rows and a single reported split/seed
limit external claims. See [generalization assessment](generalization-limitations.md).
SHAP's 50 class-balanced records describe that selected sample; LIME's six cases
are local explanations. Neither proves deployment validity. Port ablation is
exploratory on the same holdout, not independent traffic. A stronger future
test needs additional independent captures or reliable session identifiers.

Concrete corrections: the obsolete notebook plan named UNSW-NB15; it now names
the implemented MQTT-IoT-IDS2020 pipeline. Current main has **16 tests**; the
historical PR #46 notebook deliberately checks that PR head and six tests.
Feature arithmetic is **32 raw − 4 removed = 28 candidates − 1 training-constant
= 27**, rather than 29 → 27. No experiment was changed merely to lower a score.

## Ready and remaining

- Prepared: [slides 4–6 words/Q&A](kien-presentation-current.md),
  [fresh-clone commands](dataset-demo.md), [new actual logs/recording](../results/kien-dec2-verification/README.md),
  existing contribution/dashboard evidence and reviewed data documentation.
- **Kien:** open the actual shared 13-slide deck, practice the three slides and
  demo twice, record real time and actual display readability in
  [the checklist](kien-thursday-checklist.md), confirm his own contribution and
  AI disclosure in #38, and give Nastassja actual rehearsal availability.
- **Independent runner:** attach their actual name, commit, versions, log and
  verifier output to #19. Daniel's offer is not a completed run. One valid
  bundle can support #19/#6/#32 and #14.
- **Team:** export the actual 13-slide PPTX/PDF into the repo, confirm roles,
  rehearse the whole talk, check UIW-PMD attribution and retain the final
  submission receipt. The older ten-slide draft does not satisfy this export.

No personal deck access, attendance, rehearsal or independent run is inferred
from prepared materials.

## Discord text to copy

```text
I read both group chats and the updated checklist/speaker guide. I updated my
part for slides 4–6 (3:30 target), corrected the stale dataset/demo instructions,
and prepared current fresh-clone commands and an offline fallback.

The new Codex-assisted technical run used clean main bdcafb6: all 16 tests
passed, data stayed 95,120 train / 23,781 test / 27 features, and RF reproduced
99.9411%, with SHAP and LIME completed. Clone + pipeline took about 66 seconds
here; that is technical runtime, not my speaking rehearsal or a guarantee on
the classroom laptop. Actual logs/manifest/recording are included in the update.

I found Mia's #31 acceptance and checked that all five source hashes match.
Dataset acceptance can be completed while independent setup verification stays
separate. The high score is supported for this random holdout; new-network or
independent-session performance remains unverified. The accepted baseline and
disclosed limitations are unchanged.

Still needed: my actual timed practice/display check and contribution confirmation;
the independent runner's real log on #19; the official 13-slide PPTX/PDF in the
repo; and our full rehearsal/final submission evidence.
```
