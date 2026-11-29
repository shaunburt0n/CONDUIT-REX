"""Minimal local execution telemetry; no model calls or prompt content.

The log is bounded (threat model S6): when events.jsonl reaches max_bytes it is renamed to
events.1.jsonl (older files shift up) and only `backups` old files are kept.
"""
import json
import os
from pathlib import Path
from threading import Lock

MAX_BYTES = 10 * 1024 * 1024
BACKUPS = 5


class RexLog:
    def __init__(self, directory: Path, max_bytes: int = MAX_BYTES, backups: int = BACKUPS):
        self.path = directory / "rex" / "events.jsonl"
        self._max_bytes = max_bytes
        self._backups = backups
        self._lock = Lock()

    def _rotate(self) -> None:
        for n in range(self._backups - 1, 0, -1):
            older = self.path.with_name(f"events.{n}.jsonl")
            if older.exists():
                os.replace(older, self.path.with_name(f"events.{n + 1}.jsonl"))
        os.replace(self.path, self.path.with_name("events.1.jsonl"))

    def append(self, event: dict) -> None:
        with self._lock:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            if self.path.exists() and self.path.stat().st_size >= self._max_bytes:
                try:
                    self._rotate()
                except OSError:
                    pass  # e.g. the file is open in a viewer on Windows; keep appending and retry next time
            with self.path.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(event, separators=(",", ":")) + "\n")
