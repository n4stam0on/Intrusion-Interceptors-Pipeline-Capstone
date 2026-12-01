# Kien's clean-checkout execution — December 1

Source: `6bdf5cb5ee1c3166d77bbf4bfde3b588bfe2d28d`, based on merged main
`1791a8d`, with only the Windows dependency-filename collision removed.
A new detached worktree was created at this commit. Both the recorder manifest
and RF metrics report **working_tree_dirty: false**; the checkout stayed clean.
The virtual environment and raw data were prepared beforehand, outside this
worktree. Installation and checkout creation are not part of the recording.

This is **Codex-assisted author-side verification**, not independent teammate
acceptance, human rehearsal or instructor approval. Python 3.12.10 on Windows;
actual installed versions are in `pip-freeze.txt`.

```powershell
python scripts/run_demo.py --input-dir <local-five-Bi-flow-CSV-directory> --run-name kien-dec1-clean-fixed
```

| Check | Observed result |
| --- | --- |
| Dependencies | `pip check` passes |
| Tests | All 12 pass |
| Real-data verifier | PASS; 95,120 training / 23,781 test / 27 features |
| Logical arrays | All six hashes match the saved baseline |
| RF | 23,767 / 23,781 correct; 99.941129%; 14 errors |
| SHAP | 50 held-out records, 10 per class; global and class summaries saved |
| LIME | Six records, including a false-negative attack; summary saved |
| Provenance | Both explanations match this run's model, data bundle and metrics hashes |
| Recording | Eight successful commands; 97.969 seconds excluding installation |

Open `playback.html` locally for offline playback. `session.cast` is the
asciinema v2 command recording; `transcript.txt` is searchable actual output.
This is terminal execution evidence, not screen/camera video of the team.
Predictions, labeled matrix, metrics and sampled explanation outputs are retained.
Raw data, NPZ/model binaries and large generated LIME HTML are omitted.

`evidence-checks.json` records logical comparisons, provenance and artifact
checksums. The complete run needs more than one minute; rehearse about three
minutes with transitions on the presentation machine or disclose a shorter
live segment and use the full recording as backup.

The earlier `initial-run-manifest.json` honestly reports the dirty Windows
checkout caused by tracked `Requirements.txt` / `requirements.txt` colliding.
`working-tree-at-run.patch` records that initial difference. Those historical
files are not the final clean run. The lowercase dependency entry already
existed on main; the fix removes only its obsolete uppercase counterpart.

A different teammate still needs to link their own successful run to #19, if
it is not already posted elsewhere. Do not attribute this automated execution
to Mia or another member, and do not claim it records their rehearsal.
