# Current dataset and live-demo setup — December 2

Kien: slides **4–6**, target **3:30 including live run**. See
[speaking cues](kien-presentation-current.md). This replaces pending-merge
instructions: PRs #46/#45/#48 are merged, #39/#8 are closed, and the current
suite has 16 tests.

## Prepare once, before presenting

Use permitted Python 3.12. Keep the environment and raw data outside the future
clone. Example PowerShell layout:

```powershell
New-Item -ItemType Directory -Force C:\capstone | Out-Null
Set-Location C:\capstone
py -3.12 -m venv venv
git clone https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone.git setup
.\venv\Scripts\python.exe -m pip install -r .\setup\requirements-completion.txt
.\venv\Scripts\python.exe -m pip check
```

Keep `setup` as a backup; deletion is unnecessary. Use a new destination if it
exists. Invoking Python directly avoids changing activation policy. A blocked
pandas DLL needs an authorized different environment or administrator resolution,
not an App Control bypass.

Place the five `biflow_*.csv` files from [dataset access](dataset-and-access.md)
in `C:\capstone\mqtt-data` before presenting. Hashes identify the tested Kaggle
replication, not an untested official archive.

## Live sequence: fresh source, prepared environment and raw data

```powershell
Set-Location C:\capstone
git clone https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone.git demo-dec3-a
if ($LASTEXITCODE -ne 0) { throw 'Clone failed; disclose failure and use backup.' }
Set-Location demo-dec3-a
git rev-parse HEAD
git status --porcelain
..\venv\Scripts\python.exe scripts/run_demo.py --input-dir ..\mqtt-data
if ($LASTEXITCODE -ne 0) { throw 'Run failed; retain log and use disclosed backup.' }
```

Before execution, fresh-checkout porcelain output should be empty. Use a **new
clone name** each attempt; preserve earlier evidence. The recorder saves a unique
ignored `results/demo-runs/` folder with exact commit, dirty-tree state, eight
command exit codes, duration, transcript and offline playback. Inspect the
manifest before calling a run successful.

Expected: **16 tests**, five source checksums, six logical-array hashes,
**95,120 train / 23,781 test / 27 features**, **99.9411%** RF, and SHAP/LIME
completion. Compressed NPZ/model byte hashes are not logical-array checks.
The [December 2 check](../results/kien-dec2-verification/README.md) records actual
current-main execution; timing varies by machine and does not include human speech.

## Fallback and actual practice

Open `results/kien-dec2-verification/playback.html` beforehand, or the earlier
December 1 backup if the latest evidence PR is not merged. If live execution
fails, say so and show the dated backup. Playback defaults to 4x: select 1x for
real-time playback or disclose acceleration. Check the actual presentation
display and time the whole speaking/demo sequence twice. Record measurements in
[Kien's checklist](kien-thursday-checklist.md). Automated execution is not a
human rehearsal or projector test.

## Independent verification — #19 / #6 / #32

Another person must attach their actual name, date, exact commit, package
versions, full output and verifier report to #19. One complete bundle can support
all three issues. On current main, using the layout above:

```powershell
..\venv\Scripts\python.exe -m unittest discover -s tests -v
..\venv\Scripts\python.exe src/verify_prepared_data.py --input-dir ..\mqtt-data
```

The [Colab reviewer notebook](https://colab.research.google.com/github/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/blob/main/notebooks/verify_pr46_colab.ipynb)
is a **historical six-test PR #46** check. It checks out that PR head, not current
main. Report its actual scope/commit. Its log can support preprocessing review
but does not establish current integrated RF/SHAP/LIME execution. Mia's blocked
import remains a blocked attempt.
