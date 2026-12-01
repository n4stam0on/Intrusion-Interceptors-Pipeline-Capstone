"""Record real capstone commands without overwriting the committed results."""

import argparse
import hashlib
import html
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import time
from datetime import datetime, timezone


class Recorder:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.started = time.monotonic()
        self.events = []
        self.commands = []

    def emit(self, text):
        self.events.append([round(time.monotonic() - self.started, 3), "o", text])
        print(text, end="", flush=True)

    def run(self, command, cwd):
        self.emit("\n$ " + shlex.join(map(str, command)) + "\n")
        started = time.monotonic()
        process = subprocess.Popen(
            list(map(str, command)), cwd=cwd, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace",
            env={**os.environ, "PYTHONUNBUFFERED": "1", "MPLBACKEND": "Agg"},
        )
        with process.stdout:
            for line in process.stdout:
                self.emit(line)
        code = process.wait()
        self.commands.append({"argv": list(map(str, command)), "exit_code": code,
                              "seconds": round(time.monotonic() - started, 3)})
        if code:
            raise subprocess.CalledProcessError(code, command)

    def save(self, metadata):
        header = {"version": 2, "width": 120, "height": 40,
                  "timestamp": int(time.time()),
                  "title": "Intrusion Interceptors: actual AI-run command recording"}
        cast = "\n".join(json.dumps(x) for x in [header, *self.events]) + "\n"
        (self.directory / "session.cast").write_text(cast, encoding="utf-8")
        (self.directory / "transcript.txt").write_text(
            "".join(x[2] for x in self.events), encoding="utf-8")
        manifest = {**metadata, "commands": self.commands,
                    "elapsed_seconds": round(time.monotonic() - self.started, 3)}
        (self.directory / "manifest.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        # No CDN or external scripts: the backup works offline.
        payload = json.dumps(self.events).replace("<", "\\u003c")
        page = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Intrusion Interceptors command recording</title>
<style>body{background:#101823;color:#e6edf3;font:18px system-ui;margin:2rem}
button,select{font:inherit;padding:.4rem;margin-right:.5rem}pre{white-space:pre-wrap;
overflow-wrap:anywhere;background:#182536;padding:1rem;font:16px monospace}
.note{max-width:85ch;color:#b8c9dc}</style>
<h1>Intrusion Interceptors: recorded pipeline</h1>
<p class="note">Actual AI-executed commands and output. This is backup execution
evidence, not a human presentation, rehearsal, or independent teammate attestation.</p>
<p>Source commit: <code>COMMIT</code>. Status: <strong>STATUS</strong>.</p>
<button id="play">Play / pause</button><button id="reset">Restart</button>
<button id="all">Show complete output</button><label>Speed <select id="speed">
<option value="1">1x</option><option value="4" selected>4x</option>
<option value="10">10x</option></select></label><pre id="screen"></pre>
<script>const events=EVENTS;let index=0,clock=0,playing=false,last=performance.now();
const screen=document.getElementById('screen');
document.getElementById('play').onclick=()=>{playing=!playing;last=performance.now()};
document.getElementById('reset').onclick=()=>{index=0;clock=0;playing=false;screen.textContent=''};
document.getElementById('all').onclick=()=>{playing=false;index=events.length;
screen.textContent=events.map(e=>e[2]).join('')};
function frame(now){if(playing){clock+=(now-last)/1000*Number(document.getElementById('speed').value);
while(index<events.length&&events[index][0]<=clock)screen.textContent+=events[index++][2];
if(index===events.length)playing=false;}last=now;requestAnimationFrame(frame)}
requestAnimationFrame(frame);</script></html>"""
        page = page.replace("COMMIT", html.escape(str(metadata["git_commit"])))
        page = page.replace("STATUS", html.escape(metadata["status"]))
        (self.directory / "playback.html").write_text(
            page.replace("EVENTS", payload), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--run-name", help="New run directory name, never overwritten")
    args = parser.parse_args()
    repository = Path(__file__).resolve().parents[1]
    raw = args.input_dir.resolve()
    if not raw.is_dir():
        parser.error("Input directory does not exist")
    name = args.run_name or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    if Path(name).name != name or name in {".", ".."}:
        parser.error("Run name must be one directory name")
    directory = repository / "results/demo-runs" / name
    directory.mkdir(parents=True, exist_ok=False)
    recorder = Recorder(directory)
    source = repository / "src"
    metadata = {
        "executed_at_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=repository, text=True).strip(),
        "working_tree_dirty": bool(subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=repository, text=True).strip()),
        "recorder_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "executor": "AI-assisted automated command run, not human rehearsal",
        "status": "RUNNING",
    }
    python = sys.executable
    commands = [
        ([python, "--version"], repository),
        ([python, "-m", "pip", "check"], repository),
        ([python, "-m", "unittest", "discover", "-s", "tests", "-v"], repository),
        ([python, source / "verify_prepared_data.py", "--input-dir", raw,
          "--output-dir", directory / "data/processed/verification",
          "--report", directory / "results/data-verification.json"], directory),
        ([python, source / "preprocess_dataset.py", "--input-dir", raw,
          "--output-dir", directory / "data/processed", "--no-csv"], directory),
        ([python, source / "train_random_forest.py"], directory),
        ([python, source / "explain_shap.py"], directory),
        ([python, source / "explain_lime.py"], directory),
    ]
    failed = False
    try:
        for command, cwd in commands:
            recorder.run(command, cwd)
        metadata["status"] = "PASS"
    except (OSError, subprocess.CalledProcessError) as error:
        failed = True
        metadata["status"] = "FAIL"
        metadata["error"] = str(error)
        recorder.emit("\nFAILED: " + str(error) + "\n")
    finally:
        recorder.save(metadata)
        print("\nRecording:", directory / "playback.html")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
