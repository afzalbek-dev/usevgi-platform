"""API routers package for USevgi Platform."""

from usevgi.api.routes_profiles import router as profiles_router
from usevgi.api.routes_discovery import router as discovery_router
from usevgi.api.routes_matches import router as matches_router
from usevgi.api.routes_messages import router as messages_router
from usevgi.api.routes_stories import router as stories_router
from usevgi.api.routes_wallet import router as wallet_router
from usevgi.api.routes_safety import router as safety_router
from usevgi.api.routes_analytics import router as analytics_router

__all__ = [
    "profiles_router",
    "discovery_router",
    "matches_router",
    "messages_router",
    "stories_router",
    "wallet_router",
    "safety_router",
    "analytics_router",
]
