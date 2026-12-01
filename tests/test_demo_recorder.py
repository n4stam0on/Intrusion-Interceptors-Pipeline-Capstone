import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/run_demo.py"
spec = importlib.util.spec_from_file_location("demo_recorder", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class RecorderTests(unittest.TestCase):
    def test_records_actual_output_and_safe_offline_playback(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            recorder = module.Recorder(root)
            recorder.run([sys.executable, "-c", "print('</script> actual output')"], root)
            recorder.save({"git_commit": "fixture", "status": "PASS"})
            events = [json.loads(line) for line in (root / "session.cast").read_text().splitlines()]
            self.assertEqual(events[0]["version"], 2)
            self.assertIn("</script> actual output", (root / "transcript.txt").read_text())
            self.assertIn("\\u003c/script>", (root / "playback.html").read_text())
            self.assertEqual(json.loads((root / "manifest.json").read_text())["commands"][0]["exit_code"], 0)

    def test_failed_command_is_not_counted_as_pass(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            recorder = module.Recorder(root)
            with self.assertRaises(subprocess.CalledProcessError):
                recorder.run([sys.executable, "-c", "raise SystemExit(7)"], root)
            self.assertEqual(recorder.commands[0]["exit_code"], 7)
