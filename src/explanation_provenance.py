"""Fail closed when an explanation's model or input differs from its training run."""
import hashlib
import json
from pathlib import Path
from importlib.metadata import version
from datetime import datetime, timezone


def file_hash(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_training_run(model_path, data_path):
    metrics_path = Path(model_path).with_name("metrics.json")
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    for key, path in (("model_sha256", model_path), ("data_bundle_sha256", data_path)):
        if metrics.get(key) != file_hash(path):
            raise ValueError(f"Explanation provenance mismatch: {key}. Rerun training first.")
    return {"model_sha256": metrics["model_sha256"],
            "data_bundle_sha256": metrics["data_bundle_sha256"],
            "training_metrics_sha256": file_hash(metrics_path),
            "executed_at_utc": datetime.now(timezone.utc).isoformat(),
            "packages": {name: version(name) for name in ("numpy", "scikit-learn", "shap", "lime")}}
