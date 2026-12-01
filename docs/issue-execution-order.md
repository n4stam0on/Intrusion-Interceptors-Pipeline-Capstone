# Issue execution order and blockers

December 1, 2026. Scope: issues assigned to n4stam0on and YassinKhodir,
including shared parents. The live issue header is authoritative if status
changes after this snapshot. Completed implementation does not imply a human
review, rehearsal, official-source equivalence or exact paper reproduction.

## Technical evidence supplied

| Issues | Evidence / result |
| --- | --- |
| #18, #20 | Dataset inventory and paper/team decision record merged in #47. Wiki refreshed December 1. |
| #17 | Verified Bi-flow training, saved predictions/probabilities and labeled matrix. 23,767/23,781 correct, 14 errors. |
| #27 | Fresh isolated Python 3.12 install, pip check, imports, ten tests and full-data verifier passed. requirements.txt includes completion pins; requirements-clean-lock.txt snapshots transitive versions. |
| #35 | TreeExplainer, 50 selected examples, global ranking plus 135 feature/output-class rows and provenance. |
| #36 | Six deterministic LIME examples, including the MQTT error predicted normal, with provenance and limitations. |
| #29 | Paper-to-implementation map, deviations, final output links and corrected Wiki method. |

## Next actions in dependency order

| Issue | Status / prerequisite | Next action |
| --- | --- | --- |
| #19 | Technical setup done. #27 supplies dependencies. Awaiting human evidence only. | Attach the teammate's reported successful run with identity, commit, versions and output. |
| #6 | Blocked by #19. | Close after independent setup evidence is attached. |
| #28 | Effective parameters saved. Full-paper citation check remains. | Confirm any claimed paper-provided RF settings against the team's full paper. Publisher preview exposes only abstract/metadata. Do not attribute defaults to the paper. |
| #14 | Blocked by #22, #23, #31, #32 and the paper-method scope decision. | Data owner reconciles acceptance and documented deviations. This audit does not silently change their issues. |
| #8 | Blocked by #14 and #28. | Confirm scope and paper fidelity. IP removal/no scaling remains a deviation rather than a completed paper step. |
| #43 | Depends on #28. #35/#36 implementation supplied. | Model owner reviews final documentation and explicitly signs off. |
| #30 | Content ready, evidence supplied by #17/#35/#36. | Team confirms speaking roles/timing and coordinates actual rehearsal. |
| #44 | Human timing/rehearsal requires #30's agreed speaking plan. | Model speaker rehearses the tested commands and saves timing/backup evidence. |
| #9 | Depends on #30. | Record actual progress-presentation preparation/delivery evidence. A new final draft cannot attest to an earlier presentation. |
| #38 | Depends on #30 and #44 plus every member's confirmation. | Attach actual presentation/review work and each member's dated contribution confirmation. |
| #13 | Blocked by #38. | Finish the final contribution audit after confirmations. |
| #37 | Blocked by #43 and #38 for final sign-off. | Technical Wiki/repository audit is done. Finish final model review, contributions and final report consistency. |
| #10 | Blocked by #37. | Complete ongoing Wiki maintenance after final audit sign-off. |
| #12 | Blocked by #30, #40, #42, #44, #37 and #38. | Rehearse, record the final demo, confirm instructor delivery requirements, then submit. |

Dependencies describe closure order, not a ban on parallel work. Slides and
rehearsal scheduling can progress while documentation approvals are pending.
The instructor's duration, Canvas slot and deadlines take precedence over
proposed timing. Do not check live-demo, rehearsal or submission boxes from
AI command output alone.

## Ready-made evidence locations

- [Model configuration and explanation guide](model-and-explainability.md)
- [Execution audit](issue-completion-audit.md)
- [Presentation preparation](presentation-preparation.md)
- [Submission checklist](submission-readiness.md)
- [Contribution log](../CONTRIBUTIONS.md)
- [Editable slide draft](https://chatgpt.com/space/page_ee846e4f0d248191858111fd15fb7ccb)
