"""FastAPI application factory for USevgi Platform."""

from contextlib import asynccontextmanager
from typing import Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from usevgi.config import Settings, get_settings
from usevgi.database.repository import USevgiRepository
from usevgi.api import (
    profiles_router,
    discovery_router,
    matches_router,
    messages_router,
    stories_router,
    wallet_router,
    safety_router,
    analytics_router,
)


def create_app(
    settings: Optional[Settings] = None,
    repo: Optional[USevgiRepository] = None,
) -> FastAPI:
    """Create and configure USevgi Platform FastAPI application."""
    app_settings = settings or get_settings()
    app_repo = repo or USevgiRepository(app_settings.sqlite_path)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        await app_repo.init_db()
        yield

    app = FastAPI(
        title="USevgi Platform API",
        description="Scalable Social & Dating Platform Backend with AI Matchmaking, Geolocation Discovery, Realtime Messaging, and Virtual Gifts",
        version="1.0.0",
        lifespan=lifespan,
    )

    # State injection
    app.state.settings = app_settings
    app.state.repo = app_repo

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Routers
    app.include_router(profiles_router)
    app.include_router(discovery_router)
    app.include_router(matches_router)
    app.include_router(messages_router)
    app.include_router(stories_router)
    app.include_router(wallet_router)
    app.include_router(safety_router)
    app.include_router(analytics_router)

    @app.get("/", tags=["Health"])
    async def root():
        return {
            "name": "USevgi Platform",
            "version": "1.0.0",
            "status": "online",
            "environment": app_settings.app_env,
        }

    @app.get("/health", tags=["Health"])
    async def health_check():
        return {
            "status": "healthy",
            "service": "usevgi-platform",
            "database": "connected",
            "environment": app_settings.app_env,
        }

    return app
