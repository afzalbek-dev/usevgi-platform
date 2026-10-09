"""Models module for USevgi Platform."""

from usevgi.models.user import (
    UserProfile,
    UserProfileCreate,
    UserProfileUpdate,
    UserCandidate,
    Gender,
    LookingFor,
)
from usevgi.models.match import (
    Match,
    SwipeAction,
    SwipeRequest,
    SwipeResponse,
)
from usevgi.models.message import (
    Message,
    MessageCreate,
    MessageType,
)
from usevgi.models.story import (
    Story,
    StoryCreate,
)
from usevgi.models.wallet import (
    SendGiftRequest,
    GiftTransaction,
    CoinTopupRequest,
    GIFT_PRICES,
)
from usevgi.models.safety import (
    BlockUserRequest,
    ReportUserRequest,
    UserReport,
)
from usevgi.models.analytics import (
    USevgiAnalytics,
)

__all__ = [
    "UserProfile",
    "UserProfileCreate",
    "UserProfileUpdate",
    "UserCandidate",
    "Gender",
    "LookingFor",
    "Match",
    "SwipeAction",
    "SwipeRequest",
    "SwipeResponse",
    "Message",
    "MessageCreate",
    "MessageType",
    "Story",
    "StoryCreate",
    "SendGiftRequest",
    "GiftTransaction",
    "CoinTopupRequest",
    "GIFT_PRICES",
    "BlockUserRequest",
    "ReportUserRequest",
    "UserReport",
    "USevgiAnalytics",
]
