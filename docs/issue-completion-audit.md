# December 1 issue execution audit

Performed by Codex at Nastassja's request on the implementation descended from
main `a3202c1ef57096ba539d870f68247d457b71059f`. This audit adds complete effective
RF parameters, class-level SHAP CSV, dependency documentation and fresh setup
evidence. Original Yassin/Kien/Mia work remains separately credited.

## Fresh environment

Created a new Python 3.12 virtual environment **without system site packages**.
Installed `requirements.txt`, which includes requirements-completion.txt.
`pip check` reports no broken requirements. Imports succeeded for NumPy, pandas,
scikit-learn, SHAP, LIME, joblib and matplotlib. The transitive package snapshot
is requirements-clean-lock.txt. Python 3.12.14, NumPy 2.3.5, pandas 2.2.3,
scikit-learn 1.8.0, matplotlib 3.10.8, joblib 1.5.3, SHAP 0.54.1 and LIME 0.2.0.1.

All ten synthetic tests passed. The real-data verifier rebuilt the five files
twice and passed with 95,120 train, 23,781 test and 27 features. Its saved report
is [clean-environment-verification.json](../results/clean-environment-verification.json).
It records file/logical hashes, versions, timing and source revision.

RF retraining in that fresh environment retained 99.94112947310878% accuracy,
23,767 correct predictions and 14 errors. Global SHAP and all six LIME examples
also ran in the fresh environment. Their updated configs bind the retrained
model/data/metrics by hash. The global rankings and selected LIME records match
the prior run. The new class SHAP CSV contains 27 features for each of five
output classes. Rebuilding did not change the model settings or split.

Training metrics disclose the source commit and dirty tree. The dirty tree
includes these completion changes and regenerated outputs. The later publication
commit is a different Git object; do not misrepresent it as the runtime revision.

## Wiki review and publication

Read all eleven Wiki content pages and the sidebar at the November 17 snapshot.
Corrected the two remaining wrong 99.16% RF targets in Risks and Sprint Plan.
Refreshed all eleven content pages through GitHub's Wiki editor. Current method,
dataset and result mapping remain Bi-flow / RF / 99.99% Table 2 comparison.
Old report/log/result prose is explicitly labeled historical rather than silently
presented as the current merge state. Source and independent-acceptance caveats
remain. The sidebar still links the existing pages and required no change.

Verified published Wiki revision:
`e3144981429faa310de82118e463add52f8efdfe`.

## Outstanding evidence

The coordinator reports a teammate completed verification. No successful dated
teammate attestation was found in the assigned issue threads; attach that existing
evidence rather than inventing it or requiring an unnecessary duplicate run.
The previously blocked Windows pandas import is still a blocked attempt.

The publisher page confirms the paper's identity, date, dataset and classifiers,
but the accessible page is a subscription preview. It does not expose the full
RF hyperparameter discussion. See
[publisher DOI](https://link.springer.com/article/10.1007/s10207-025-01036-w).
The existing Section 4.2/Table 2 mapping derives from the team's earlier paper
audit. A model owner must verify any precise paper-parameter claim against the
team's full paper before #28 closes. This audit does not assert that a setting
is absent from the entire paper just because the preview omits it.

Model-document approval, contribution confirmations, presentation timing,
live demonstration, recording and rehearsal require actual human evidence.
See [issue execution order](issue-execution-order.md). No official IEEE archive
equivalence or independent-network generalization is claimed.
