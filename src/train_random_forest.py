
from pathlib import Path
import json
import argparse
import hashlib
import platform
import subprocess
import time
from datetime import datetime, timezone
from importlib.metadata import version

import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)

# 1. Find the prepared dataset
parser = argparse.ArgumentParser(description="Train the RF baseline and save auditable evaluation artifacts")
parser.add_argument("--data", type=Path, default=Path("data/processed/mqtt_iot_ids2020_biflow_split.npz"))
parser.add_argument("--output-dir", type=Path, default=Path("results/random_forest"))
args = parser.parse_args()
data_path = args.data

if not data_path.exists():
    raise FileNotFoundError(
        "Prepared dataset not found. Run preprocessing first."
    )

# 2. Load the training and testing data
data = np.load(data_path, allow_pickle=False)

X_train = data["X_train"]
X_test = data["X_test"]
y_train = data["y_train"]
y_test = data["y_test"]
class_names = data["class_names"].tolist()
feature_names = data["feature_names"].tolist()
expected_classes = ["normal", "scan_A", "scan_sU", "sparta", "mqtt_bruteforce"]
if class_names != expected_classes:
    raise ValueError("Unexpected class order in prepared bundle")
if len(set(feature_names)) != len(feature_names):
    raise ValueError("Duplicate feature names")
if {"target", "is_attack", "ip_src", "ip_dst", "proto"}.intersection(feature_names):
    raise ValueError("Excluded target or identifier in features")
for X, y in ((X_train, y_train), (X_test, y_test)):
    if X.ndim != 2 or y.ndim != 1 or len(X) != len(y) or not len(X):
        raise ValueError("Invalid feature/target dimensions")
    if X.shape[1] != len(feature_names) or not np.isfinite(X).all():
        raise ValueError("Invalid feature count or non-finite values")
    if not np.issubdtype(y.dtype, np.integer) or set(np.unique(y)) != set(range(5)):
        raise ValueError("Expected all five integer target classes")

# 3. Create the Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

# 4. Train the model
print("Training Random Forest...")
started = time.perf_counter()
model.fit(X_train, y_train)
training_seconds = time.perf_counter() - started

# 5. Test the model
predictions = model.predict(X_test)
probabilities = model.predict_proba(X_test)
labels = list(range(5))
report = classification_report(y_test, predictions, labels=labels,
                               target_names=class_names, output_dict=True, zero_division=0)
matrix = confusion_matrix(y_test, predictions, labels=labels)

accuracy = accuracy_score(y_test, predictions)

print(f"Accuracy: {accuracy:.4%}")
print(classification_report(y_test, predictions, zero_division=0))
print("Confusion matrix:")
print(confusion_matrix(y_test, predictions))

# 6. Save the model and results
output_dir = args.output_dir
output_dir.mkdir(parents=True, exist_ok=True)

joblib.dump(model, output_dir / "random_forest_model.joblib")

# Save labels in the canonical order on both matrix axes.
import pandas as pd
pd.DataFrame(matrix, index=class_names, columns=class_names).rename_axis(
    "true_class / predicted_class").to_csv(output_dir / "confusion_matrix.csv")
pd.DataFrame({name: report[name] for name in [*class_names, "macro avg", "weighted avg"]}).T.to_csv(
    output_dir / "classification_report.csv", index_label="class_or_average")
prediction_frame = pd.DataFrame({
    "test_index": np.arange(len(y_test)), "actual_id": y_test, "predicted_id": predictions,
    "actual_class": [class_names[i] for i in y_test],
    "predicted_class": [class_names[i] for i in predictions],
})
for i, name in enumerate(class_names):
    prediction_frame[f"probability_{name}"] = probabilities[:, i]
prediction_frame.to_csv(output_dir / "predictions.csv", index=False)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay
fig, ax = plt.subplots(figsize=(9, 8))
ConfusionMatrixDisplay(matrix, display_labels=class_names).plot(
    ax=ax, values_format="d", xticks_rotation=35, colorbar=False)
ax.set_title("Random Forest Bi-flow test-set confusion matrix")
fig.tight_layout()
fig.savefig(output_dir / "confusion_matrix.png", dpi=160)
plt.close(fig)

def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

metrics = {
    "executed_at_utc": datetime.now(timezone.utc).isoformat(),
    "accuracy": float(accuracy),
    "n_estimators": 100,
    "random_state": 42,
    "model_parameters": model.get_params(deep=False),
    "train_rows": len(X_train),
    "test_rows": len(X_test),
    "feature_count": X_train.shape[1],
    "correct_predictions": int((predictions == y_test).sum()),
    "incorrect_predictions": int((predictions != y_test).sum()),
    "class_names": class_names,
    "feature_names": feature_names,
    "classification_report": report,
    "confusion_matrix_rows_true_columns_predicted": matrix.tolist(),
    "training_seconds": training_seconds,
    "python": platform.python_version(),
    "platform": platform.system(),
    "packages": {name: version(name) for name in ("numpy", "pandas", "scikit-learn", "joblib")},
    "git_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
    "working_tree_dirty": bool(subprocess.check_output(["git", "status", "--porcelain"], text=True).strip()),
    "training_script_sha256": sha256_file(__file__),
    "data_bundle_sha256": sha256_file(data_path),
    "model_sha256": sha256_file(output_dir / "random_forest_model.joblib"),
    "predictions_sha256": sha256_file(output_dir / "predictions.csv"),
    "scope": "Team RF baseline, random stratified holdout; not independent-session validation",
}

with open(output_dir / "metrics.json", "w") as file:
    json.dump(metrics, file, indent=4)

print("Model and results saved!")
