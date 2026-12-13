import logging

from backend.api.logging_setup import JsonFormatter


def test_secrets_are_masked():
    record = logging.LogRecord("t", logging.INFO, "f", 1, "got FLAG{abc123}", None, None)
    record.data = {"password": "hunter2-test", "nested": {"answer": "secret-answer"}}
    out = JsonFormatter().format(record)
    for secret in ("abc123", "hunter2-test", "secret-answer"):
        assert secret not in out
