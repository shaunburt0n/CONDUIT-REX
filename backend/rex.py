"""Minimal local execution telemetry; no model calls or prompt content."""
import json
from pathlib import Path
from threading import Lock


class RexLog:
    def __init__(self, directory: Path):
        self.path = directory / "rex" / "events.jsonl"
        self._lock = Lock()

    def append(self, event: dict) -> None:
        with self._lock:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(event, separators=(",", ":")) + "\n")
