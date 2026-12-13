"""Тела запросов. Ответы описываются по мере реализации."""
from pydantic import BaseModel, Field, SecretStr

from .errors import ErrorCode


class ErrorBody(BaseModel):
    code: ErrorCode


class Register(BaseModel):
    email: str
    full_name: str
    password: SecretStr
    join_code: str = Field(min_length=8, max_length=8)


class Login(BaseModel):
    email: str
    password: SecretStr


class GroupCreate(BaseModel):
    name: str


class GroupJoin(BaseModel):
    join_code: str = Field(min_length=8, max_length=8)


class AssignmentCreate(BaseModel):
    group_id: int
    scenario_id: int
    open_at: str
    due_at: str
    passes_at: int = Field(ge=0, le=100)


class SessionStart(BaseModel):
    assignment_id: int


class Submission(BaseModel):
    objective_code: str
    answer: str


class HintOpen(BaseModel):
    objective_code: str


class Override(BaseModel):
    total: int = Field(ge=0, le=100)
    comment: str
