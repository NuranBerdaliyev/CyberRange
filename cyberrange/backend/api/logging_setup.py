"""Логи в виде JSON-строк, секреты вырезаются (NFR-09, NB-11)."""
import json
import logging
import re
from datetime import datetime, timezone

SECRET_KEYS = {"password", "password_hash", "flag", "answer", "token", "cookie", "authorization"}
FLAG_RE = re.compile(r"FLAG\{[^}]*\}")
MASK = "***"


def redact(value):
    if isinstance(value, dict):
        return {k: MASK if str(k).lower() in SECRET_KEYS else redact(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [redact(v) for v in value]
    if isinstance(value, str):
        return FLAG_RE.sub(MASK, value)
    return value


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        entry = {
            "ts": datetime.fromtimestamp(record.created, timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "msg": redact(record.getMessage()),
        }
        entry.update(redact(getattr(record, "data", {})))
        if record.exc_info:
            entry["exc"] = redact(self.formatException(record.exc_info))
        return json.dumps(entry, ensure_ascii=False, default=str)


def setup_logging(level: str = "INFO") -> None:
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    root = logging.getLogger()
    root.handlers = [handler]
    root.setLevel(level.upper())
