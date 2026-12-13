"""Ошибки предметной области (раздел 14.1 ТЗ).

HTTP-коды здесь - ЧЕРНОВИК, их нужно согласовать командой.
NOT_IMPLEMENTED - временный код для заглушек, в ТЗ его нет.
"""
from enum import Enum


class ErrorCode(str, Enum):
    ALREADY_ACTIVE = "ALREADY_ACTIVE"
    QUOTA_HOST = "QUOTA_HOST"
    SCENARIO_UNAVAILABLE = "SCENARIO_UNAVAILABLE"
    PROVISION_FAILED = "PROVISION_FAILED"
    SESSION_EXPIRED = "SESSION_EXPIRED"
    RATE_LIMITED = "RATE_LIMITED"
    FORBIDDEN = "FORBIDDEN"
    VALIDATION = "VALIDATION"
    NOT_IMPLEMENTED = "NOT_IMPLEMENTED"


HTTP_STATUS = {
    ErrorCode.ALREADY_ACTIVE: 409,
    ErrorCode.QUOTA_HOST: 429,
    ErrorCode.SCENARIO_UNAVAILABLE: 404,
    ErrorCode.PROVISION_FAILED: 502,
    ErrorCode.SESSION_EXPIRED: 410,
    ErrorCode.RATE_LIMITED: 429,
    ErrorCode.FORBIDDEN: 403,
    ErrorCode.VALIDATION: 422,
    ErrorCode.NOT_IMPLEMENTED: 501,
}


class ApiError(Exception):
    def __init__(self, code: ErrorCode):
        super().__init__(code.value)
        self.code = code
