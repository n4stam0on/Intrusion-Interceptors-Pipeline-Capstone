# Kien's contribution evidence and attribution check

Checked December 1, 2026 through GitHub. Account: **mvpmvpmvpmvpmvp**.
This is an evidence map, not an agreed grade, hours claim or human attestation.

| Work | Issue evidence | Authored PR evidence | Status |
| --- | --- | --- | --- |
| Dataset inventory/loading checks | Shared #1 and loading #21 | [#5](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/5) | Merged; both issues closed |
| Cleaning, class labels/features and split | #14, #22, #23 | [#16](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/16) | Merged; #22/#23 closed; #14 retains method/acceptance gates |
| Training-only feature selection and repeatable handoff | #23, #31, #32 | [#46](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/46) | Merged; independent/lead acceptance remains separate |
| Separate evaluation/class-order follow-up | Evaluation and reference evidence | Follow-up commits in [Mia's #48](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/48) | Merged; preserve Mia's original evaluation authorship |
| Windows filename fix, clean run, source review and final backups | #28, #37, #38, #39, #40 | [#54](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/54) | Open for review, stacked on coordinator #53 |

GitHub identifies Kien as the author of PRs #5, #16 and #46. It also maps the
new backup commit `542068093a1d66f41ac316e15476a4152d9cbc0a` to Kien as both
author and committer. The configured commit identity uses Kien's GitHub noreply
address. No attribution rewrite or artificial commits were needed.

## Why GitHub lists four closed assigned issues but PMD shows three

GitHub's closed-issue query for Kien returns **#1, #21, #22 and #23**. Issue #1
is assigned jointly to Kien, Mia and Nastassja. The saved dashboard export uses
a single `assignee` field and attributes #1 to `n4stam0on`, so its Analytics
table reports three closed assigned issues for Kien. This is a representation
difference, not a reason to remove a teammate or change issue ownership.

Other count boundaries:

- PMD's 28-commit total comes from its loaded history; Recent Activity separately
  shows new #54 branch commits and Wiki events while #54 awaits merge.
- PMD's three merged PRs correspond to Kien's merged #5, #16 and #46. An open
  #54 must not be counted as a merged PR.
- The Activity count of seven closure events is not the same as three closed
  assigned issues. Some closure actions concern shared or differently assigned work.
- Zero story points reflects missing estimates. Preserve this caveat when
  explaining the work division, as the instructor requests.

See [original dashboard evidence](../results/uiw-pmd-dec1/README.md) and
[CONTRIBUTIONS.md](../CONTRIBUTIONS.md). Original member contributions and
Codex-assisted follow-up remain separately attributed. Kien still needs to
check his own entry and describe his actual speaking/rehearsal contribution.
