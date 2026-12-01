import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
import numpy as np

NAMES = ["normal", "scan_A", "scan_sU", "sparta", "mqtt_bruteforce"]
SCRIPT = Path(__file__).resolve().parents[1] / "src/train_random_forest.py"


class ModelArtifactsTests(unittest.TestCase):
    def run_fixture(self, root, *, reverse=False, nonfinite=False):
        y = np.repeat(np.arange(5), 8)
        X = np.column_stack([y * 100, np.arange(40)]).astype(float)
        if nonfinite:
            X[0, 0] = np.inf
        path = root / "split.npz"
        np.savez_compressed(path, X_train=X, X_test=X[::2], y_train=y,
                            y_test=y[::2], feature_names=np.array(["a", "b"]),
                            class_names=np.array(NAMES[::-1] if reverse else NAMES))
        return subprocess.run([sys.executable, str(SCRIPT), "--data", str(path),
                               "--output-dir", str(root / "out")], capture_output=True, text=True)

    def test_labeled_artifacts_match_predictions(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            process = self.run_fixture(root)
            self.assertEqual(process.returncode, 0, process.stderr)
            metrics = json.loads((root / "out/metrics.json").read_text())
            self.assertEqual(metrics["class_names"], NAMES)
            self.assertEqual(metrics["model_parameters"]["n_estimators"], 100)
            self.assertEqual(metrics["model_parameters"]["random_state"], 42)
            self.assertEqual(metrics["model_parameters"]["n_jobs"], -1)
            self.assertIn("criterion", metrics["model_parameters"])
            self.assertEqual(sum(map(sum, metrics["confusion_matrix_rows_true_columns_predicted"])), 20)
            with (root / "out/predictions.csv").open() as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 20)
            for row in rows:
                self.assertEqual(row["actual_class"], NAMES[int(row["actual_id"])])
                self.assertEqual(row["predicted_class"], NAMES[int(row["predicted_id"])])
            self.assertTrue((root / "out/confusion_matrix.png").is_file())

    def test_wrong_class_order_rejected_before_output(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            process = self.run_fixture(root, reverse=True)
            self.assertNotEqual(process.returncode, 0)
            self.assertIn("class order", process.stderr)
            self.assertFalse((root / "out").exists())

    def test_nonfinite_rejected_before_output(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            process = self.run_fixture(root, nonfinite=True)
            self.assertNotEqual(process.returncode, 0)
            self.assertIn("non-finite", process.stderr)
            self.assertFalse((root / "out").exists())
