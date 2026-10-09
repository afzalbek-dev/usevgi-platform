"""Pytest fixtures for USevgi Platform test suite."""

import pytest
from pathlib import Path
from starlette.testclient import TestClient

from usevgi.config import Settings
from usevgi.database.repository import USevgiRepository
from usevgi.app import create_app


@pytest.fixture
def temp_db_path(tmp_path: Path) -> Path:
    return tmp_path / "test_usevgi.db"


@pytest.fixture
def test_settings(temp_db_path: Path) -> Settings:
    return Settings(
        database_url=f"sqlite:///{temp_db_path}",
        app_env="testing",
        log_level="DEBUG",
    )


@pytest.fixture
async def test_repo(temp_db_path: Path) -> USevgiRepository:
    repo = USevgiRepository(temp_db_path)
    await repo.init_db()
    return repo


@pytest.fixture
def test_app(test_settings: Settings, test_repo: USevgiRepository):
    return create_app(
        settings=test_settings,
        repo=test_repo,
    )


@pytest.fixture
def client(test_app) -> TestClient:
    with TestClient(test_app) as c:
        yield c
