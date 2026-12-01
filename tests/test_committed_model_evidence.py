import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "committed_evidence", ROOT / "scripts/verify_committed_model_evidence.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class CommittedEvidenceTests(unittest.TestCase):
    def test_main_artifacts_pass(self):
        self.assertEqual(audit.verify(ROOT / "results")["errors"], 14)

    def test_windows_artifacts_disclose_line_ending_conversion(self):
        result = audit.verify(ROOT / "results/kien-dec1-verification")
        self.assertEqual(result["status"], "PASS")
        # Exact/converted depends on the host checkout's Git newline settings.
        self.assertIn(result["explanation_provenance"]["shap"]["training_metrics"]["match"],
                      ("exact bytes", "line-ending conversion only"))

    def test_line_ending_match_does_not_accept_changed_content(self):
        with tempfile.TemporaryDirectory() as temporary:
            p = Path(temporary) / "metrics.json"
            p.write_bytes(b'{"value": 1}\n')
            expected = audit.hashlib.sha256(b'{"value": 1}\r\n').hexdigest()
            self.assertEqual(audit.archived_hash_match(p, expected)["match"],
                             "line-ending conversion only")
            p.write_bytes(b'{"value": 2}\n')
            with self.assertRaisesRegex(ValueError, "beyond line endings"):
                audit.archived_hash_match(p, expected)

    def test_changed_explanation_model_identity_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "results"
            for relative in ("random_forest/metrics.json", "random_forest/predictions.csv",
                             "random_forest/confusion_matrix.csv", "shap/run_config.json"):
                target = root / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / "results" / relative, target)
            p = root / "shap/run_config.json"
            config = json.loads(p.read_text())
            config["model_sha256"] = "changed"
            p.write_text(json.dumps(config))
            with self.assertRaisesRegex(ValueError, "model/data identity mismatch"):
                audit.verify(root)
