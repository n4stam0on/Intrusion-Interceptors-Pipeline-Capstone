import json
import tempfile
import unittest
from pathlib import Path
from src.explanation_provenance import file_hash, verify_training_run


class ExplanationProvenanceTests(unittest.TestCase):
    def test_matching_inputs_accepted_and_changed_model_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            model, data = root / "model.joblib", root / "split.npz"
            model.write_bytes(b"model")
            data.write_bytes(b"data")
            (root / "metrics.json").write_text(json.dumps({
                "model_sha256": file_hash(model), "data_bundle_sha256": file_hash(data)}))
            self.assertEqual(verify_training_run(model, data)["model_sha256"], file_hash(model))
            model.write_bytes(b"changed model")
            with self.assertRaisesRegex(ValueError, "provenance mismatch"):
                verify_training_run(model, data)
