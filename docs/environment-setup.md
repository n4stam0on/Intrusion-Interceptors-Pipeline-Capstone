# Python Environment and Project Setup

Owner: Nastassja Monreal (documentation coordination)  
Related issues: #6, #19, #27, #32

## Supported baseline

For the December 1 integrated completion path, use Python 3.12 and
`requirements-completion.txt`. The executed environment used Python 3.12.14.
The original model record used Python 3.11.9 with `requirements-lock.txt`.
These are separate recorded environments; do not combine their dependency files.

PRs #46–#52 are integrated. The later Windows execution used Python 3.12.10,
passed all 12 tests, the verifier, RF, SHAP and LIME, and matched six logical
baseline hashes. See [recorded evidence](../results/kien-dec1-verification/README.md).
These are AI-run checks, separate from human acceptance. `requirements.txt`
points to the completion pins; notebook interfaces such as Jupyter are
optional tools, not installed by that minimal pipeline dependency file.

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

The merged verifier and tests are available on main. Save generated evidence
under results/; do not commit raw CSVs.

## 6. Train and explain the model

Run the merged Random Forest, SHAP and LIME entry points in
[model-and-explainability.md](model-and-explainability.md). Confirm that inputs
are the generated Bi-flow split and the reported model is Random Forest.

The paper comparison is 99.99% for Random Forest Bi-flow in Table 2. The recorded
team result is 99.9411%; do not relabel that number as the paper's result.

## 7. Run tests

```powershell
python -m unittest discover -s tests -v
```

If a command is unavailable, first confirm that the branch or PR containing it is checked out. If imports fail, confirm the virtual environment is active and rerun dependency installation.

## Known environment blocker

Mia attempted independent verification with Python 3.11.9 on November 16, 2026. Windows Application Control blocked a DLL during pandas initialization; a direct pandas import reproduced the error before project tests ran. This is a blocked attempt, not a passing test or proof of a project-code defect. Do not disable or bypass Application Control. Use an authorized environment or consult the device administrator.

Evidence: [PR #46 verification attempt](https://github.com/n4stam0on/Intrusion-Interceptors-Pipeline-Capstone/pull/46#issuecomment-6939465756).

The older #46 data-only constraints describe a separate historical environment. Do not combine them with the completion pins in `requirements.txt`. Use the current commands above for integrated execution; compare logical hashes against historical evidence.

The twelve tests use synthetic fixtures and command-recording checks and do not verify real-dataset counts.
On main, with the five actual CSVs present, also run:

```powershell
python src/verify_prepared_data.py --input-dir data/raw/kaggle-replication --report results/independent-data-verification.json
```

Record the ten passing tests, expected dimensions, Python/package versions,
generated report, and logical-hash comparison with the baseline. Keep raw
datasets outside Git.

## Clean-checkout evidence for issue #19

A teammate other than the author should record:

- operating system and Python version;
- dependency file used and `pip check` result;
- preprocessing row/feature counts;
- test result;
- model command and output from the same main commit;
- any deviation or troubleshooting step.

Issue #19 should remain open until this independent clean-checkout test is attached or linked.
