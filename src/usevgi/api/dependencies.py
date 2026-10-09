"""FastAPI dependencies for USevgi Platform."""

from fastapi import Request
from usevgi.config import Settings
from usevgi.database.repository import USevgiRepository


def get_settings(request: Request) -> Settings:
    return request.app.state.settings


def get_repo(request: Request) -> USevgiRepository:
    return request.app.state.repo
