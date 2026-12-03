# December 2 clean-clone technical check

Kien-requested **Codex-assisted author-side execution**, not independent
teammate verification, personal rehearsal or a projector-readability check.

- Source: `bdcafb62a4135f84091ab351ea8dbd37391deba0` (main at clone).
- Fresh clone; recorder reports `working_tree_dirty: false`.
- Existing external Python 3.12.10 environment and external five raw CSVs;
  installation/download excluded from timing.
- Eight commands passed: version, pip check, **16 tests**, verifier,
  preprocessing, RF, SHAP and LIME.
- Recorder duration: **63.500 seconds**. A separate outer PowerShell stopwatch
  measured **66.155 seconds for clone plus pipeline**. Only the inner duration
  is encoded in the manifest; neither includes human speaking.
- **95,120 train / 23,781 test / 27 features**. All six logical-array hashes
  equal the committed `results/data-verification.json` baseline. Five raw
  source hashes also match that record.
- RF: **23,767 / 23,781 correct = 99.941129%**, 14 errors. SHAP completed on 50
  class-balanced records; LIME completed six cases, including an error.

[Manifest](manifest.json) · [Transcript](transcript.txt) ·
[Verifier](data-verification.json) · [Offline playback](playback.html) ·
[Terminal events](session.cast)

Playback defaults to **4x**; choose 1x for real time or disclose acceleration.
Absolute paths in original records identify this computer; no execution
provenance was rewritten. Generated model/split/explanation binaries remain
in the fresh local clone. This compact publication contains actual logs and
verification, not every generated binary. The earlier full artifacts in
`results/kien-dec1-verification/` have their own distinct identities.

No model/preprocessing code or accepted baseline changed. Within-capture
holdout results do not establish independent-network generalization.
