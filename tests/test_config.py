"""Tests for USevgi Platform configuration."""

from usevgi.config import Settings, get_settings


def test_settings_defaults():
    s = Settings(database_url="sqlite:///./custom.db")
    assert s.app_name == "usevgi-platform"
    assert s.port == 8000
    assert s.default_max_distance_km == 50.0


def test_sqlite_path_resolution():
    s = Settings(database_url="sqlite:///./data/usevgi.db")
    path = s.sqlite_path
    assert path.name == "usevgi.db"


def test_cached_settings():
    s1 = get_settings()
    s2 = get_settings()
    assert s1 is s2
