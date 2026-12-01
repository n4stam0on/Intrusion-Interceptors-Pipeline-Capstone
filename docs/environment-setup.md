# Python Environment and Project Setup

Owner: Nastassja Monreal (documentation coordination)  
Related issues: #6, #19, #27, #32

## Supported baseline

For the December 1 integrated completion path, use Python 3.12 and
`requirements-completion.txt`. The executed environment used Python 3.12.14.
The original model record used Python 3.11.9 with `requirements-lock.txt`.
These are separate recorded environments; do not combine their dependency files.

PRs #46, #49, #45 and #48 are now integrated into main. Ten synthetic tests and
the real-data verifier passed on main commit `4f3d5a7` before the evaluation
documentation merge. These are AI-run checks, separate from human acceptance.

## 1. Clone and enter the repository

```powershell
git clone https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone.git
cd Intrusion-Interceptors-Pipeline-Capstone
```

## 2. Create an isolated environment

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

macOS or Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

## 3. Install dependencies

For the current main branch:

```powershell
python -m pip install -r requirements-completion.txt
python -m pip check
```

To reproduce the historical Python 3.11 model environment instead, create a
separate Python 3.11 environment and use its original lockfile:

```powershell
python -m pip install -r requirements-lock.txt
python -m pip check
```

Do not commit `.venv/` or credentials.

## 4. Add the Bi-flow data locally

Download MQTT-IoT-IDS2020 from the verified source described in [dataset-and-access.md](dataset-and-access.md). Place only these five files under `data/raw/kaggle-replication/`:

- `biflow_normal.csv`
- `biflow_scan_A.csv`
- `biflow_scan_sU.csv`
- `biflow_sparta.csv`
- `biflow_mqtt_bruteforce.csv`

Raw and processed datasets are intentionally ignored by Git.

## 5. Inspect and preprocess

```powershell
python src/inspect_dataset.py data/raw/kaggle-replication/biflow_normal.csv --label is_attack --full
python src/preprocess_dataset.py --input-dir data/raw/kaggle-replication
```

Repeat inspection for all five files. The current baseline should produce 95,120 training rows, 23,781 testing rows, and 27 features.

After PR #46 is available, run its verifier and tests as documented in that PR. Save generated evidence under the documented results directory; do not commit raw CSVs.

## 6. Train and explain the model

After PR #45 is available, run the Random Forest, SHAP, and LIME entry points documented by that PR. Confirm that inputs are the generated Bi-flow train/test files and that the reported model is Random Forest, not Linear SVM.

The paper comparison is 99.99% for Random Forest Bi-flow in Table 2. The current team reproduction under review reports 99.9411%; do not relabel that number as the paper's result.

## 7. Run tests

```powershell
python -m unittest discover -s tests -v
```

If a command is unavailable, first confirm that the branch or PR containing it is checked out. If imports fail, confirm the virtual environment is active and rerun dependency installation.

## Known environment blocker

Mia attempted independent verification with Python 3.11.9 on November 16, 2026. Windows Application Control blocked a DLL during pandas initialization; a direct pandas import reproduced the error before project tests ran. This is a blocked attempt, not a passing test or proof of a project-code defect. Do not disable or bypass Application Control. Use an authorized environment or consult the device administrator.

Evidence: [PR #46 verification attempt](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/46#issuecomment-6939465756).

For PR #46’s constrained data baseline, follow its Python 3.12 setup in `docs/dataset-demo.md` and install with `python -m pip install -r Requirements.txt -c requirements-data-verification.txt`. The Python 3.11 model environment and Python 3.12 data environment are separately recorded; compare logical hashes rather than assuming identical outputs.

The unit tests use synthetic fixtures and do not verify real-dataset counts. On PR #46’s branch, with the five actual CSVs present, also run:

```powershell
python src/verify_prepared_data.py --input-dir data/raw/kaggle-replication --report results/independent-data-verification.json
```

Record the six passing tests, expected dimensions, Python/package versions, generated report, and logical-hash comparison with the baseline. Keep raw datasets outside Git.

## Clean-checkout evidence for issue #19

A teammate other than the author should record:

- operating system and Python version;
- dependency file used and `pip check` result;
- preprocessing row/feature counts;
- test result;
- model command and output, when PR #45 is available;
- any deviation or troubleshooting step.

Issue #19 should remain open until this independent clean-checkout test is attached or linked.
