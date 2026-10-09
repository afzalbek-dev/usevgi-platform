"""Async SQLite database repository for USevgi Platform."""

import json
import logging
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import List, Optional, Tuple, Dict, Any
import aiosqlite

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
from usevgi.engine.matchmaking import MatchmakingEngine

logger = logging.getLogger(__name__)


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class USevgiRepository:
    """Asynchronous repository for USevgi dating, matching, and social features."""

    def __init__(self, db_path: Path):
        self.db_path = db_path

    async def init_db(self) -> None:
        """Create tables and indexes, and seed sample profiles if empty."""
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("PRAGMA foreign_keys = ON;")

            # 1. Users table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    full_name TEXT NOT NULL,
                    age INTEGER NOT NULL,
                    gender TEXT NOT NULL,
                    looking_for TEXT NOT NULL,
                    bio TEXT DEFAULT '',
                    city TEXT DEFAULT '',
                    latitude REAL DEFAULT 0.0,
                    longitude REAL DEFAULT 0.0,
                    interests_json TEXT DEFAULT '[]',
                    photos_json TEXT DEFAULT '[]',
                    coins_balance INTEGER DEFAULT 100,
                    is_verified INTEGER DEFAULT 0,
                    is_premium INTEGER DEFAULT 0,
                    is_active INTEGER DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

            # 2. Swipes table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS swipes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    from_user_id INTEGER NOT NULL,
                    to_user_id INTEGER NOT NULL,
                    action TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(from_user_id, to_user_id),
                    FOREIGN KEY (from_user_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (to_user_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)

            # 3. Matches table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS matches (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user1_id INTEGER NOT NULL,
                    user2_id INTEGER NOT NULL,
                    is_active INTEGER DEFAULT 1,
                    matched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(user1_id, user2_id),
                    FOREIGN KEY (user1_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (user2_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)

            # 4. Messages table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sender_id INTEGER NOT NULL,
                    receiver_id INTEGER NOT NULL,
                    content TEXT NOT NULL,
                    msg_type TEXT DEFAULT 'text',
                    media_url TEXT DEFAULT '',
                    is_read INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (receiver_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)

            # 5. Stories table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS stories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    media_url TEXT NOT NULL,
                    caption TEXT DEFAULT '',
                    views_count INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    expires_at TIMESTAMP NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)

            # 6. Gift Transactions
            await db.execute("""
                CREATE TABLE IF NOT EXISTS gift_transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sender_id INTEGER NOT NULL,
                    receiver_id INTEGER NOT NULL,
                    gift_type TEXT NOT NULL,
                    coins_amount INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (receiver_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)

            # 7. Blocks table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS blocks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    blocker_id INTEGER NOT NULL,
                    blocked_id INTEGER NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(blocker_id, blocked_id),
                    FOREIGN KEY (blocker_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (blocked_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)

            # 8. Reports table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS reports (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    reporter_id INTEGER NOT NULL,
                    reported_id INTEGER NOT NULL,
                    reason TEXT NOT NULL,
                    details TEXT DEFAULT '',
                    status TEXT DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (reporter_id) REFERENCES users(id) ON DELETE CASCADE,
                    FOREIGN KEY (reported_id) REFERENCES users(id) ON DELETE CASCADE
                );
            """)

            await db.commit()

        # Seed initial sample data if empty
        await self._seed_defaults()
        logger.info("USevgi Platform database initialized and verified.")

    async def _seed_defaults(self) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("SELECT COUNT(*) FROM users")
            count = (await cursor.fetchone())[0]

            if count == 0:
                now_iso = utc_now().isoformat()
                sample_users = [
                    (
                        "aziza_love",
                        "aziza@usevgi.uz",
                        "Aziza Karimova",
                        23,
                        Gender.FEMALE.value,
                        LookingFor.MALE.value,
                        "Graphic designer from Tashkent. Love coffee, art museums, and indie music.",
                        "Tashkent",
                        41.2995,
                        69.2401,
                        json.dumps(["Coffee", "Art", "Travel", "Music", "Photography"]),
                        json.dumps(["https://images.unsplash.com/photo-1494790108377-be9c29b29330"]),
                        250,
                        1,
                        1,
                    ),
                    (
                        "shaxzod_dev",
                        "shaxzod@usevgi.uz",
                        "Shaxzod Alimov",
                        26,
                        Gender.MALE.value,
                        LookingFor.FEMALE.value,
                        "Software engineer & fitness enthusiast. Always ready for hiking and coding.",
                        "Tashkent",
                        41.3111,
                        69.2797,
                        json.dumps(["Tech", "Fitness", "Hiking", "Coffee", "Travel"]),
                        json.dumps(["https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d"]),
                        150,
                        1,
                        0,
                    ),
                    (
                        "madina_sam",
                        "madina@usevgi.uz",
                        "Madina Yusupova",
                        22,
                        Gender.FEMALE.value,
                        LookingFor.MALE.value,
                        "Architecture student in Samarkand. Love books, cinema, and photography.",
                        "Samarkand",
                        39.6542,
                        66.9597,
                        json.dumps(["Books", "Architecture", "Cinema", "Photography"]),
                        json.dumps(["https://images.unsplash.com/photo-1524504388940-b1c1722653e1"]),
                        100,
                        1,
                        0,
                    ),
                ]

                for u in sample_users:
                    await db.execute(
                        """
                        INSERT INTO users (
                            username, email, full_name, age, gender, looking_for, bio, city,
                            latitude, longitude, interests_json, photos_json, coins_balance,
                            is_verified, is_premium, is_active, created_at, updated_at
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?, ?)
                        """,
                        (u[0], u[1], u[2], u[3], u[4], u[5], u[6], u[7], u[8], u[9], u[10], u[11], u[12], u[13], u[14], now_iso, now_iso),
                    )

                # Seed sample story
                story_exp = (utc_now() + timedelta(hours=24)).isoformat()
                await db.execute(
                    """
                    INSERT INTO stories (user_id, media_url, caption, views_count, created_at, expires_at)
                    VALUES (1, 'https://images.unsplash.com/photo-1494790108377-be9c29b29330', 'Morning vibes in Tashkent! ✨', 15, ?, ?)
                    """,
                    (now_iso, story_exp),
                )

                await db.commit()

    # --- User Operations ---
    async def create_user(self, payload: UserProfileCreate) -> UserProfile:
        now_iso = utc_now().isoformat()
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                """
                INSERT INTO users (
                    username, email, full_name, age, gender, looking_for, bio, city,
                    latitude, longitude, interests_json, photos_json, coins_balance,
                    is_verified, is_premium, is_active, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 100, 0, 0, 1, ?, ?)
                """,
                (
                    payload.username,
                    payload.email,
                    payload.full_name,
                    payload.age,
                    payload.gender.value,
                    payload.looking_for.value,
                    payload.bio or "",
                    payload.city or "Tashkent",
                    payload.latitude or 41.2995,
                    payload.longitude or 69.2401,
                    json.dumps(payload.interests),
                    json.dumps(payload.photos),
                    now_iso,
                    now_iso,
                ),
            )
            uid = cursor.lastrowid
            await db.commit()

            return UserProfile(
                id=uid,
                username=payload.username,
                email=payload.email,
                full_name=payload.full_name,
                age=payload.age,
                gender=payload.gender,
                looking_for=payload.looking_for,
                bio=payload.bio or "",
                city=payload.city or "Tashkent",
                latitude=payload.latitude or 41.2995,
                longitude=payload.longitude or 69.2401,
                interests=payload.interests,
                photos=payload.photos,
                coins_balance=100,
                is_verified=False,
                is_premium=False,
                is_active=True,
                created_at=utc_now(),
                updated_at=utc_now(),
            )

    async def get_user(self, user_id: int) -> Optional[UserProfile]:
        async with aiosqlite.connect(self.db_path) as db:
            async with db.execute(
                """
                SELECT id, username, email, full_name, age, gender, looking_for, bio, city,
                       latitude, longitude, interests_json, photos_json, coins_balance,
                       is_verified, is_premium, is_active, created_at, updated_at
                FROM users WHERE id = ?
                """,
                (user_id,),
            ) as cursor:
                r = await cursor.fetchone()
                if not r:
                    return None
                return UserProfile(
                    id=r[0],
                    username=r[1],
                    email=r[2],
                    full_name=r[3],
                    age=r[4],
                    gender=Gender(r[5]),
                    looking_for=LookingFor(r[6]),
                    bio=r[7] or "",
                    city=r[8] or "",
                    latitude=r[9] or 0.0,
                    longitude=r[10] or 0.0,
                    interests=json.loads(r[11]) if r[11] else [],
                    photos=json.loads(r[12]) if r[12] else [],
                    coins_balance=r[13] or 0,
                    is_verified=bool(r[14]),
                    is_premium=bool(r[15]),
                    is_active=bool(r[16]),
                    created_at=datetime.fromisoformat(r[17]) if isinstance(r[17], str) else r[17],
                    updated_at=datetime.fromisoformat(r[18]) if isinstance(r[18], str) else r[18],
                )

    async def update_user(self, user_id: int, payload: UserProfileUpdate) -> Optional[UserProfile]:
        existing = await self.get_user(user_id)
        if not existing:
            return None

        fn = payload.full_name if payload.full_name is not None else existing.full_name
        age = payload.age if payload.age is not None else existing.age
        bio = payload.bio if payload.bio is not None else existing.bio
        city = payload.city if payload.city is not None else existing.city
        lat = payload.latitude if payload.latitude is not None else existing.latitude
        lon = payload.longitude if payload.longitude is not None else existing.longitude
        lf = payload.looking_for.value if payload.looking_for is not None else existing.looking_for.value
        ints = json.dumps(payload.interests if payload.interests is not None else existing.interests)
        photos = json.dumps(payload.photos if payload.photos is not None else existing.photos)
        prem = 1 if (payload.is_premium if payload.is_premium is not None else existing.is_premium) else 0
        now_iso = utc_now().isoformat()

        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                """
                UPDATE users SET full_name = ?, age = ?, bio = ?, city = ?, latitude = ?, longitude = ?,
                looking_for = ?, interests_json = ?, photos_json = ?, is_premium = ?, updated_at = ?
                WHERE id = ?
                """,
                (fn, age, bio, city, lat, lon, lf, ints, photos, prem, now_iso, user_id),
            )
            await db.commit()

        return await self.get_user(user_id)

    # --- Discovery & Matchmaking ---
    async def get_discovery_candidates(
        self, viewer_id: int, max_distance_km: float = 500.0, limit: int = 20
    ) -> List[UserCandidate]:
        viewer = await self.get_user(viewer_id)
        if not viewer:
            return []

        async with aiosqlite.connect(self.db_path) as db:
            # Filter out: self, already swiped, blocked
            query = """
                SELECT id, username, email, full_name, age, gender, looking_for, bio, city,
                       latitude, longitude, interests_json, photos_json, coins_balance,
                       is_verified, is_premium, is_active, created_at, updated_at
                FROM users
                WHERE id != ?
                  AND is_active = 1
                  AND id NOT IN (SELECT to_user_id FROM swipes WHERE from_user_id = ?)
                  AND id NOT IN (SELECT blocked_id FROM blocks WHERE blocker_id = ?)
                  AND id NOT IN (SELECT blocker_id FROM blocks WHERE blocked_id = ?)
            """
            params: List[Any] = [viewer_id, viewer_id, viewer_id, viewer_id]

            if viewer.looking_for != LookingFor.EVERYONE:
                query += " AND gender = ?"
                params.append(viewer.looking_for.value)

            async with db.execute(query, params) as cursor:
                rows = await cursor.fetchall()

        candidates: List[UserCandidate] = []
        for r in rows:
            prof = UserProfile(
                id=r[0],
                username=r[1],
                email=r[2],
                full_name=r[3],
                age=r[4],
                gender=Gender(r[5]),
                looking_for=LookingFor(r[6]),
                bio=r[7] or "",
                city=r[8] or "",
                latitude=r[9] or 0.0,
                longitude=r[10] or 0.0,
                interests=json.loads(r[11]) if r[11] else [],
                photos=json.loads(r[12]) if r[12] else [],
                coins_balance=r[13] or 0,
                is_verified=bool(r[14]),
                is_premium=bool(r[15]),
                is_active=bool(r[16]),
                created_at=datetime.fromisoformat(r[17]) if isinstance(r[17], str) else r[17],
                updated_at=datetime.fromisoformat(r[18]) if isinstance(r[18], str) else r[18],
            )
            candidate_card = MatchmakingEngine.evaluate_candidate(viewer, prof)
            if candidate_card.distance_km <= max_distance_km:
                candidates.append(candidate_card)

        # Sort by highest compatibility score first
        candidates.sort(key=lambda c: c.compatibility_score, reverse=True)
        return candidates[:limit]

    # --- Swipes & Match Creation ---
    async def process_swipe(self, payload: SwipeRequest) -> SwipeResponse:
        from_id = payload.from_user_id
        to_id = payload.to_user_id

        if from_id == to_id:
            raise ValueError("Cannot swipe on self")

        target_user = await self.get_user(to_id)
        if not target_user:
            raise ValueError("Target user does not exist")

        now_iso = utc_now().isoformat()
        is_match = False

        async with aiosqlite.connect(self.db_path) as db:
            # 1. Record or update swipe
            await db.execute(
                """
                INSERT INTO swipes (from_user_id, to_user_id, action, created_at)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(from_user_id, to_user_id) DO UPDATE SET action = excluded.action
                """,
                (from_id, to_id, payload.action.value, now_iso),
            )

            # 2. Check for mutual like
            if payload.action in (SwipeAction.LIKE, SwipeAction.SUPERLIKE):
                cursor = await db.execute(
                    """
                    SELECT action FROM swipes
                    WHERE from_user_id = ? AND to_user_id = ? AND action IN ('like', 'superlike')
                    """,
                    (to_id, from_id),
                )
                reverse_swipe = await cursor.fetchone()

                if reverse_swipe:
                    # Mutual match!
                    u1 = min(from_id, to_id)
                    u2 = max(from_id, to_id)
                    await db.execute(
                        """
                        INSERT OR IGNORE INTO matches (user1_id, user2_id, is_active, matched_at)
                        VALUES (?, ?, 1, ?)
                        """,
                        (u1, u2, now_iso),
                    )
                    is_match = True

            await db.commit()

        return SwipeResponse(
            action=payload.action,
            is_match=is_match,
            matched_profile=target_user if is_match else None,
        )

    async def get_matches(self, user_id: int) -> List[UserProfile]:
        async with aiosqlite.connect(self.db_path) as db:
            query = """
                SELECT CASE WHEN user1_id = ? THEN user2_id ELSE user1_id END
                FROM matches
                WHERE (user1_id = ? OR user2_id = ?) AND is_active = 1
                ORDER BY matched_at DESC
            """
            async with db.execute(query, (user_id, user_id, user_id)) as cursor:
                rows = await cursor.fetchall()
                partner_ids = [r[0] for r in rows]

        matched_users: List[UserProfile] = []
        for pid in partner_ids:
            u = await self.get_user(pid)
            if u:
                matched_users.append(u)
        return matched_users

    # --- Messaging ---
    async def send_message(self, payload: MessageCreate) -> Message:
        # Check blocks
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                """
                SELECT COUNT(*) FROM blocks
                WHERE (blocker_id = ? AND blocked_id = ?) OR (blocker_id = ? AND blocked_id = ?)
                """,
                (payload.sender_id, payload.receiver_id, payload.receiver_id, payload.sender_id),
            )
            blocked_count = (await cursor.fetchone())[0]
            if blocked_count > 0:
                raise ValueError("Cannot send message: user is blocked")

            now_iso = utc_now().isoformat()
            cursor = await db.execute(
                """
                INSERT INTO messages (sender_id, receiver_id, content, msg_type, media_url, is_read, created_at)
                VALUES (?, ?, ?, ?, ?, 0, ?)
                """,
                (
                    payload.sender_id,
                    payload.receiver_id,
                    payload.content,
                    payload.msg_type.value,
                    payload.media_url or "",
                    now_iso,
                ),
            )
            msg_id = cursor.lastrowid
            await db.commit()

        return Message(
            id=msg_id,
            sender_id=payload.sender_id,
            receiver_id=payload.receiver_id,
            content=payload.content,
            msg_type=payload.msg_type,
            media_url=payload.media_url or "",
            is_read=False,
            created_at=utc_now(),
        )

    async def get_conversation(
        self, user1_id: int, user2_id: int, limit: int = 50
    ) -> List[Message]:
        async with aiosqlite.connect(self.db_path) as db:
            # Mark incoming messages as read
            await db.execute(
                "UPDATE messages SET is_read = 1 WHERE sender_id = ? AND receiver_id = ?",
                (user2_id, user1_id),
            )
            await db.commit()

            query = """
                SELECT id, sender_id, receiver_id, content, msg_type, media_url, is_read, created_at
                FROM messages
                WHERE (sender_id = ? AND receiver_id = ?) OR (sender_id = ? AND receiver_id = ?)
                ORDER BY id ASC
                LIMIT ?
            """
            async with db.execute(query, (user1_id, user2_id, user2_id, user1_id, limit)) as cursor:
                rows = await cursor.fetchall()
                return [
                    Message(
                        id=r[0],
                        sender_id=r[1],
                        receiver_id=r[2],
                        content=r[3],
                        msg_type=MessageType(r[4]),
                        media_url=r[5] or "",
                        is_read=bool(r[6]),
                        created_at=datetime.fromisoformat(r[7]) if isinstance(r[7], str) else r[7],
                    )
                    for r in rows
                ]

    # --- Stories ---
    async def post_story(self, payload: StoryCreate) -> Story:
        now_iso = utc_now().isoformat()
        exp_iso = (utc_now() + timedelta(hours=24)).isoformat()

        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                """
                INSERT INTO stories (user_id, media_url, caption, views_count, created_at, expires_at)
                VALUES (?, ?, ?, 0, ?, ?)
                """,
                (payload.user_id, payload.media_url, payload.caption or "", now_iso, exp_iso),
            )
            sid = cursor.lastrowid
            await db.commit()

        return Story(
            id=sid,
            user_id=payload.user_id,
            media_url=payload.media_url,
            caption=payload.caption or "",
            views_count=0,
            created_at=utc_now(),
            expires_at=utc_now() + timedelta(hours=24),
        )

    async def get_active_stories(self) -> List[Story]:
        now_iso = utc_now().isoformat()
        async with aiosqlite.connect(self.db_path) as db:
            query = """
                SELECT id, user_id, media_url, caption, views_count, created_at, expires_at
                FROM stories
                WHERE expires_at > ?
                ORDER BY id DESC
            """
            async with db.execute(query, (now_iso,)) as cursor:
                rows = await cursor.fetchall()
                return [
                    Story(
                        id=r[0],
                        user_id=r[1],
                        media_url=r[2],
                        caption=r[3] or "",
                        views_count=r[4] or 0,
                        created_at=datetime.fromisoformat(r[5]) if isinstance(r[5], str) else r[5],
                        expires_at=datetime.fromisoformat(r[6]) if isinstance(r[6], str) else r[6],
                    )
                    for r in rows
                ]

    # --- Virtual Wallet & Gifts ---
    async def topup_coins(self, user_id: int, coins: int) -> UserProfile:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "UPDATE users SET coins_balance = coins_balance + ? WHERE id = ?",
                (coins, user_id),
            )
            await db.commit()
        u = await self.get_user(user_id)
        if not u:
            raise ValueError("User not found")
        return u

    async def send_gift(self, payload: SendGiftRequest) -> GiftTransaction:
        price = GIFT_PRICES.get(payload.gift_type.lower())
        if not price:
            raise ValueError("Invalid gift type")

        sender = await self.get_user(payload.sender_id)
        receiver = await self.get_user(payload.receiver_id)
        if not sender or not receiver:
            raise ValueError("Sender or receiver not found")

        if sender.coins_balance < price:
            raise ValueError(f"Insufficient coins. Gift requires {price} coins.")

        now_iso = utc_now().isoformat()
        async with aiosqlite.connect(self.db_path) as db:
            # Deduct from sender, credit to receiver
            await db.execute(
                "UPDATE users SET coins_balance = coins_balance - ? WHERE id = ?",
                (price, sender.id),
            )
            await db.execute(
                "UPDATE users SET coins_balance = coins_balance + ? WHERE id = ?",
                (price, receiver.id),
            )

            cursor = await db.execute(
                """
                INSERT INTO gift_transactions (sender_id, receiver_id, gift_type, coins_amount, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (sender.id, receiver.id, payload.gift_type, price, now_iso),
            )
            tx_id = cursor.lastrowid
            await db.commit()

        return GiftTransaction(
            id=tx_id,
            sender_id=sender.id,
            receiver_id=receiver.id,
            gift_type=payload.gift_type,
            coins_amount=price,
            created_at=utc_now(),
        )

    # --- Safety & Moderation ---
    async def block_user(self, blocker_id: int, blocked_id: int) -> bool:
        if blocker_id == blocked_id:
            raise ValueError("Cannot block yourself")
        now_iso = utc_now().isoformat()
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                """
                INSERT OR IGNORE INTO blocks (blocker_id, blocked_id, created_at)
                VALUES (?, ?, ?)
                """,
                (blocker_id, blocked_id, now_iso),
            )
            # Deactivate any mutual matches
            u1, u2 = min(blocker_id, blocked_id), max(blocker_id, blocked_id)
            await db.execute(
                "UPDATE matches SET is_active = 0 WHERE user1_id = ? AND user2_id = ?",
                (u1, u2),
            )
            await db.commit()
        return True

    async def report_user(self, payload: ReportUserRequest) -> UserReport:
        now_iso = utc_now().isoformat()
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                """
                INSERT INTO reports (reporter_id, reported_id, reason, details, status, created_at)
                VALUES (?, ?, ?, ?, 'pending', ?)
                """,
                (payload.reporter_id, payload.reported_id, payload.reason, payload.details or "", now_iso),
            )
            rid = cursor.lastrowid
            await db.commit()

        return UserReport(
            id=rid,
            reporter_id=payload.reporter_id,
            reported_id=payload.reported_id,
            reason=payload.reason,
            details=payload.details or "",
            status="pending",
            created_at=utc_now(),
        )

    # --- Analytics ---
    async def get_analytics(self) -> USevgiAnalytics:
        async with aiosqlite.connect(self.db_path) as db:
            u_row = await (await db.execute("SELECT COUNT(*), COALESCE(SUM(is_verified), 0), COALESCE(SUM(is_premium), 0) FROM users")).fetchone()
            m_row = await (await db.execute("SELECT COUNT(*) FROM matches WHERE is_active = 1")).fetchone()
            s_row = await (await db.execute("SELECT COUNT(*) FROM swipes")).fetchone()
            msg_row = await (await db.execute("SELECT COUNT(*) FROM messages")).fetchone()
            g_row = await (await db.execute("SELECT COUNT(*) FROM gift_transactions")).fetchone()

            return USevgiAnalytics(
                total_users=u_row[0],
                verified_users_count=u_row[1],
                premium_users_count=u_row[2],
                total_matches=m_row[0],
                total_swipes=s_row[0],
                total_messages=msg_row[0],
                total_gifts_sent=g_row[0],
            )
