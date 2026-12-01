"""Audit committed result consistency without loading model binaries or raw data.

This is an artifact audit, not training, independent verification or rehearsal.
"""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

CLASSES = ["normal", "scan_A", "scan_sU", "sparta", "mqtt_bruteforce"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def archived_hash_match(path, expected):
    """Distinguish exact bytes from Git-converted LF/CRLF text evidence.

    For archived text only. Never use this for live model/NPZ verification.
    """
    content = path.read_bytes()
    actual = hashlib.sha256(content).hexdigest()
    if actual == expected:
        return {"match": "exact bytes", "checkout_sha256": actual}
    lf = content.replace(b"\r\n", b"\n")
    for name, candidate in (("LF", lf), ("CRLF", lf.replace(b"\n", b"\r\n"))):
        if hashlib.sha256(candidate).hexdigest() == expected:
            return {"match": "line-ending conversion only", "original_serialization": name,
                    "recorded_sha256": expected, "checkout_sha256": actual}
    raise ValueError("Archived text hash differs beyond line endings: " + path.name)


def verify(root):
    root = Path(root)
    metrics_path = root / "random_forest/metrics.json"
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    require(metrics["class_names"] == CLASSES, "Unexpected class order")
    features = metrics["feature_names"]
    require(len(features) == len(set(features)) == metrics["feature_count"] == 27,
            "Feature names/count mismatch")
    require(not set(features) & {"target", "is_attack", "ip_src", "ip_dst", "proto"},
            "Excluded label/identifier present")
    params = metrics["model_parameters"]
    require(params["n_estimators"] == 100 and params["random_state"] == 42
            and params["n_jobs"] == -1, "RF settings differ from documented baseline")
    predictions = rows(root / "random_forest/predictions.csv")
    require(len(predictions) == metrics["test_rows"] == 23781, "Prediction count mismatch")
    require(metrics["train_rows"] == 95120, "Training count mismatch")
    matrix = [[0] * 5 for _ in CLASSES]
    for index, row in enumerate(predictions):
        require(int(row["test_index"]) == index, "Noncanonical prediction index")
        actual, predicted = int(row["actual_id"]), int(row["predicted_id"])
        require(0 <= actual < 5 and 0 <= predicted < 5, "Invalid class ID")
        require(row["actual_class"] == CLASSES[actual]
                and row["predicted_class"] == CLASSES[predicted], "Class label mismatch")
        matrix[actual][predicted] += 1
        probs = [float(row["probability_" + name]) for name in CLASSES]
        require(all(math.isfinite(p) and 0 <= p <= 1 for p in probs)
                and math.isclose(sum(probs), 1, abs_tol=1e-10), "Invalid probabilities")
    correct = sum(matrix[i][i] for i in range(5))
    require(correct == metrics["correct_predictions"] == 23767, "Correct count mismatch")
    require(len(predictions) - correct == metrics["incorrect_predictions"] == 14,
            "Error count mismatch")
    require(math.isclose(correct / len(predictions), metrics["accuracy"], abs_tol=1e-14),
            "Accuracy mismatch")
    require(matrix == metrics["confusion_matrix_rows_true_columns_predicted"],
            "Metrics matrix mismatch")
    csv_matrix = rows(root / "random_forest/confusion_matrix.csv")
    require([next(iter(r.values())) for r in csv_matrix] == CLASSES, "Matrix row order mismatch")
    require([[int(r[c]) for c in CLASSES] for r in csv_matrix] == matrix,
            "Labeled CSV matrix mismatch")
    for i, name in enumerate(CLASSES):
        report = metrics["classification_report"][name]
        precision = matrix[i][i] / sum(r[i] for r in matrix)
        recall = matrix[i][i] / sum(matrix[i])
        require(report["support"] == sum(matrix[i]) and
                math.isclose(report["precision"], precision, abs_tol=1e-12) and
                math.isclose(report["recall"], recall, abs_tol=1e-12),
                "Per-class metric mismatch: " + name)
    configs = {}
    provenance = {}
    for method in ("shap", "lime"):
        config = json.loads((root / method / "run_config.json").read_text(encoding="utf-8"))
        configs[method] = config
        require(config["class_names"] == CLASSES, method + " class order mismatch")
        require(config["model_sha256"] == metrics["model_sha256"] and
                config["data_bundle_sha256"] == metrics["data_bundle_sha256"],
                method + " recorded model/data identity mismatch")
        provenance[method] = {
            "recorded_model_data_identity": "match (binaries not loaded)",
            "training_metrics": archived_hash_match(metrics_path, config["training_metrics_sha256"])}
    selected = configs["shap"]["selected_test_indices"]
    require(all(isinstance(i, int) and 0 <= i < len(predictions) for i in selected),
            "SHAP index outside saved holdout")
    require(len(selected) == len(set(selected)) == 50 and
            Counter(predictions[i]["actual_class"] for i in selected) ==
            Counter({name: 10 for name in CLASSES}), "SHAP sample is not ten per true class")
    require(configs["shap"]["feature_names"] == features, "SHAP feature order mismatch")
    global_rows = rows(root / "shap/feature_importance.csv")
    class_rows = rows(root / "shap/class_feature_importance.csv")
    require(len(global_rows) == 27 and {r["feature"] for r in global_rows} == set(features),
            "SHAP global coverage mismatch")
    require(len(class_rows) == 135 and
            {(r["output_class"], r["feature"]) for r in class_rows} ==
            {(name, feature) for name in CLASSES for feature in features},
            "SHAP output-class coverage mismatch")
    grouped = defaultdict(list)
    for row in class_rows:
        value = float(row["mean_absolute_shap"])
        require(math.isfinite(value) and value >= 0, "Invalid class SHAP value")
        grouped[row["feature"]].append(value)
    for row in global_rows:
        require(math.isclose(float(row["importance"]), sum(grouped[row["feature"]]) / 5,
                             abs_tol=1e-12), "Global/class SHAP aggregation mismatch")
    config = configs["lime"]
    require(config["num_samples"] == 1000 and config["num_features"] == 10
            and config["random_state"] == 42, "LIME settings mismatch")
    expected = [next(i for i, r in enumerate(predictions)
                     if r["actual_class"] == name and r["predicted_class"] == name)
                for name in CLASSES]
    expected.append(next(i for i, r in enumerate(predictions)
                         if r["actual_class"] != r["predicted_class"]))
    require(config["selected_test_indices"] == expected, "LIME selection mismatch")
    lime_rows = rows(root / "lime/lime_explanations.csv")
    require(Counter(int(r["record_index"]) for r in lime_rows) ==
            Counter({i: 10 for i in expected}), "LIME case/feature count mismatch")
    for row in lime_rows:
        prediction = predictions[int(row["record_index"])]
        require(row["actual_class"] == prediction["actual_class"] and
                row["predicted_class"] == prediction["predicted_class"] and
                math.isfinite(float(row["lime_weight"])), "LIME class/weight mismatch")
    return {"status": "PASS", "bundle": root.as_posix(), "test_rows": len(predictions),
            "correct": correct, "errors": len(predictions) - correct,
            "accuracy": metrics["accuracy"], "class_order": CLASSES,
            "confusion_matrix": matrix, "explanation_provenance": provenance,
            "shap_sample": "50 unique indices, ten per true class",
            "shap_coverage": "27 global features, 135 output-class/feature pairs",
            "lime_indices": expected,
            "scope": "Committed artifact consistency only; no model/raw-data execution or human attestation"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    print(json.dumps(verify(args.results_dir), indent=2))
