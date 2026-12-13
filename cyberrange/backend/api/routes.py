"""Публичный API из раздела 14.1 ТЗ. Пока все методы - заглушки."""
from fastapi import APIRouter

from . import schemas as s
from .errors import ApiError, ErrorCode

router = APIRouter(prefix="/api", responses={501: {"model": s.ErrorBody}})


def todo():
    raise ApiError(ErrorCode.NOT_IMPLEMENTED)


@router.post("/auth/register", tags=["auth"])
def register(body: s.Register): todo()


@router.post("/auth/login", tags=["auth"])
def login(body: s.Login): todo()


@router.post("/auth/logout", tags=["auth"])
def logout(): todo()


@router.get("/me", tags=["auth"])
def me(): todo()


@router.post("/groups", tags=["groups"])
def create_group(body: s.GroupCreate): todo()


@router.post("/groups/join", tags=["groups"])
def join_group(body: s.GroupJoin): todo()


@router.get("/groups/{group_id}", tags=["groups"])
def get_group(group_id: int): todo()


@router.post("/assignments", tags=["assignments"])
def create_assignment(body: s.AssignmentCreate): todo()


@router.get("/assignments", tags=["assignments"])
def list_assignments(): todo()


@router.get("/scenarios/{slug}", tags=["scenarios"])
def get_scenario(slug: str): todo()


@router.post("/sessions", tags=["sessions"])
def start_session(body: s.SessionStart): todo()


@router.get("/sessions/{session_id}", tags=["sessions"])
def get_session(session_id: int): todo()


@router.delete("/sessions/{session_id}", tags=["sessions"])
def stop_session(session_id: int): todo()


@router.post("/sessions/{session_id}/submissions", tags=["sessions"])
def submit(session_id: int, body: s.Submission): todo()


@router.post("/sessions/{session_id}/hints", tags=["sessions"])
def open_hint(session_id: int, body: s.HintOpen): todo()


@router.get("/groups/{group_id}/gradebook", tags=["teacher"])
def gradebook(group_id: int): todo()


@router.get("/groups/{group_id}/gradebook.csv", tags=["teacher"])
def gradebook_csv(group_id: int): todo()


@router.post("/sessions/{session_id}/override", tags=["teacher"])
def override(session_id: int, body: s.Override): todo()


@router.get("/sessions/{session_id}/timeline", tags=["teacher"])
def timeline(session_id: int): todo()
