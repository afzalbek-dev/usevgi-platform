"""Tests for USevgi database repository."""

import pytest
from usevgi.database.repository import USevgiRepository
from usevgi.models.user import UserProfileCreate, UserProfileUpdate, Gender, LookingFor
from usevgi.models.match import SwipeRequest, SwipeAction
from usevgi.models.message import MessageCreate
from usevgi.models.story import StoryCreate
from usevgi.models.wallet import SendGiftRequest
from usevgi.models.safety import ReportUserRequest


@pytest.mark.asyncio
async def test_initial_seeding(test_repo: USevgiRepository):
    """Seed profiles are created on init_db."""
    u1 = await test_repo.get_user(1)
    assert u1 is not None
    assert u1.username == "aziza_love"
    assert u1.age >= 18

    stories = await test_repo.get_active_stories()
    assert len(stories) >= 1


@pytest.mark.asyncio
async def test_user_profile_crud(test_repo: USevgiRepository):
    """Create, fetch, and update user profile."""
    new_user = await test_repo.create_user(
        UserProfileCreate(
            username="diyor_uz",
            email="diyor@gmail.com",
            full_name="Diyor Nematov",
            age=27,
            gender=Gender.MALE,
            looking_for=LookingFor.FEMALE,
            city="Bukhara",
            interests=["Travel", "History"],
        )
    )
    assert new_user.id > 3
    assert new_user.full_name == "Diyor Nematov"

    # Update profile
    updated = await test_repo.update_user(
        new_user.id, UserProfileUpdate(bio="Updated bio", is_premium=True)
    )
    assert updated.bio == "Updated bio"
    assert updated.is_premium is True


@pytest.mark.asyncio
async def test_swipe_and_mutual_match(test_repo: USevgiRepository):
    """When two users like each other, mutual match is created."""
    u1 = await test_repo.get_user(1)
    u2 = await test_repo.get_user(2)

    # 1. User 1 likes User 2
    res1 = await test_repo.process_swipe(
        SwipeRequest(from_user_id=u1.id, to_user_id=u2.id, action=SwipeAction.LIKE)
    )
    assert res1.is_match is False

    # 2. User 2 likes User 1 -> Mutual Match!
    res2 = await test_repo.process_swipe(
        SwipeRequest(from_user_id=u2.id, to_user_id=u1.id, action=SwipeAction.LIKE)
    )
    assert res2.is_match is True
    assert res2.matched_profile.id == u1.id

    # Verify match in list
    matches_u1 = await test_repo.get_matches(u1.id)
    assert any(m.id == u2.id for m in matches_u1)


@pytest.mark.asyncio
async def test_messages_flow(test_repo: USevgiRepository):
    """Send and retrieve conversation messages."""
    msg = await test_repo.send_message(
        MessageCreate(
            sender_id=1,
            receiver_id=2,
            content="Salom, qandaysiz?",
        )
    )
    assert msg.id is not None
    assert msg.content == "Salom, qandaysiz?"

    # Conversation retrieval
    convo = await test_repo.get_conversation(user1_id=1, user2_id=2)
    assert len(convo) >= 1
    assert convo[-1].content == "Salom, qandaysiz?"


@pytest.mark.asyncio
async def test_gift_sending_and_coins_transfer(test_repo: USevgiRepository):
    """Sending a virtual gift transfers coins from sender to receiver."""
    # User 1 has 250 coins, User 2 has 150 coins
    tx = await test_repo.send_gift(
        SendGiftRequest(sender_id=1, receiver_id=2, gift_type="rose")
    )
    assert tx.coins_amount == 10

    u1_after = await test_repo.get_user(1)
    u2_after = await test_repo.get_user(2)
    assert u1_after.coins_balance == 240
    assert u2_after.coins_balance == 160


@pytest.mark.asyncio
async def test_blocking_and_safety(test_repo: USevgiRepository):
    """Blocking deactivates matches and prevents messages."""
    # Create match first
    await test_repo.process_swipe(SwipeRequest(from_user_id=1, to_user_id=3, action=SwipeAction.LIKE))
    await test_repo.process_swipe(SwipeRequest(from_user_id=3, to_user_id=1, action=SwipeAction.LIKE))

    # Block user 3
    blocked = await test_repo.block_user(blocker_id=1, blocked_id=3)
    assert blocked is True

    # Message attempt should fail
    with pytest.raises(ValueError, match="blocked"):
        await test_repo.send_message(
            MessageCreate(sender_id=1, receiver_id=3, content="Blocked test")
        )

    # Report user
    report = await test_repo.report_user(
        ReportUserRequest(reporter_id=1, reported_id=3, reason="Spam", details="Repeated messages")
    )
    assert report.status == "pending"
