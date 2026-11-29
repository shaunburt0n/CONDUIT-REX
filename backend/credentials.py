"""API key storage and secret redaction (threat model S1).

Keys live in the operating system's credential store (Windows Credential Manager via the free
`keyring` library), never in files, the repository, the browser, REX or logs. Any secret the
app handles is registered with REDACTOR, and a log-record hook strips registered secrets and
common key formats from every log line, including tracebacks and third-party loggers.
"""
import logging
import re
from threading import Lock
from typing import Protocol

SERVICE = "CONDUIT"
NAME_PATTERN = re.compile(r"^[a-z0-9_-]{1,64}$")
MASK = "[REDACTED]"
# Common API key and token shapes, redacted even if never registered.
KEY_SHAPES = re.compile(r"\b(?:sk-(?:ant-|proj-)?[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{30,}|AIza[0-9A-Za-z_-]{30,})"
                        r"|(?<=Bearer )[A-Za-z0-9._~+/-]{16,}=*")


class Redactor:
    def __init__(self):
        self._values: set[str] = set()
        self._lock = Lock()

    def add(self, value: str) -> None:
        if value and len(value) >= 8:  # very short values would mask ordinary text
            with self._lock:
                self._values.add(value)

    def redact(self, text: str) -> str:
        with self._lock:
            values = sorted(self._values, key=len, reverse=True)
        for value in values:
            text = text.replace(value, MASK)
        return KEY_SHAPES.sub(MASK, text)


REDACTOR = Redactor()
_installed = False


def _clean(value):
    """Redact a log message or argument. Numbers and None cannot hold secrets and keep their type
    (some formatters need it, e.g. %d or Uvicorn's access log); anything else is converted to
    redacted text now, before a formatter could stringify an unredacted exception or object."""
    if value is None or isinstance(value, (int, float)):
        return value
    return REDACTOR.redact(value if isinstance(value, str) else str(value))


def install_log_redaction() -> None:
    """Redact every log record at creation time. Idempotent; applies to all loggers."""
    global _installed
    if _installed:
        return
    base = logging.getLogRecordFactory()

    def factory(*args, **kwargs):
        record = base(*args, **kwargs)
        record.msg = _clean(record.msg)
        if isinstance(record.args, tuple):
            record.args = tuple(_clean(a) for a in record.args)
        elif isinstance(record.args, dict):
            record.args = {k: _clean(v) for k, v in record.args.items()}
        if record.exc_info and record.exc_info[0] is not None:
            record.exc_text = REDACTOR.redact(logging.Formatter().formatException(record.exc_info))
        if record.stack_info:
            record.stack_info = REDACTOR.redact(record.stack_info)
        return record

    logging.setLogRecordFactory(factory)
    _installed = True


class CredentialStore(Protocol):
    def get(self, name: str) -> str | None: ...
    def set(self, name: str, value: str) -> None: ...
    def delete(self, name: str) -> None: ...


def _check_name(name: str) -> str:
    if not NAME_PATTERN.match(name):
        raise ValueError("Credential names use lowercase letters, digits, '-' or '_' (e.g. 'openai').")
    return name


class KeyringStore:
    """Operating-system credential store. On Windows this is Credential Manager."""

    def get(self, name: str) -> str | None:
        import keyring
        value = keyring.get_password(SERVICE, _check_name(name))
        if value:
            REDACTOR.add(value)
        return value

    def set(self, name: str, value: str) -> None:
        import keyring
        REDACTOR.add(value)
        keyring.set_password(SERVICE, _check_name(name), value)

    def delete(self, name: str) -> None:
        import keyring
        keyring.delete_password(SERVICE, _check_name(name))


class MemoryStore:
    """In-memory store for tests. Never use for real keys."""

    def __init__(self):
        self._values: dict[str, str] = {}

    def get(self, name: str) -> str | None:
        value = self._values.get(_check_name(name))
        if value:
            REDACTOR.add(value)
        return value

    def set(self, name: str, value: str) -> None:
        REDACTOR.add(value)
        self._values[_check_name(name)] = value

    def delete(self, name: str) -> None:
        self._values.pop(_check_name(name), None)
