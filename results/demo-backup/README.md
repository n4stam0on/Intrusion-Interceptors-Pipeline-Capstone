# Recorded pipeline backup

This folder contains an actual AI-assisted pipeline execution, not a human
rehearsal, independent teammate verification or screen-recorded presentation.

- Open playback.html locally for offline timed playback or complete output.
- transcript.txt is the complete real command output.
- session.cast is the asciinema v2 command recording.
- manifest.json records the tested source commit, recorder hash, dirty-tree
  state, timings and every command's exit code.

The execution started from main commit
`6aad99bc52f53f9942eb09a12d5fb688e756fe67` with the recorder/tests added locally.
The manifest discloses the dirty tree and records the recorder script hash.
The later publication commit is not misrepresented as the runtime revision.

The recording includes twelve passing tests, real-data verification,
preprocessing, RF training, SHAP and LIME. RF retains 23,767 correct predictions
out of 23,781 (99.941129%) and 14 errors. See the transcript for actual timings.
Machine paths point to this execution workspace and are not portable commands.
Use [the portable run guide](../../docs/demo-backup.md) to generate your own run.

This is a terminal-output recording with an offline HTML player, not an MP4 or
narrated screen recording. The team must still rehearse on the presentation
machine and satisfy the instructor's final recording format requirements.

Raw datasets, prepared arrays and generated joblib models are intentionally
excluded from this folder. Full local execution outputs remain under ignored
results/demo-runs/.
