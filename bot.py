import logging

from aiogram import Bot, Router, F
from aiogram.types import Message
from aiogram.filters import Command

from settings import settings
from utils import fetch_posts, extract_post_titles

logger = logging.getLogger(__name__)

router = Router(name="main")


@router.message(F.text.casefold() == "ping")
async def handle_ping(message: Message) -> None:
    logger.info(f"Ping from user {message.from_user.id}")
    await message.answer("🏓 pong")


@router.message(F.text.casefold() == "posts")
async def handle_posts(message: Message) -> None:
    user_id = message.from_user.id
    logger.info(f"Posts request from user {user_id}")

    try:
        posts = await fetch_posts()

        if not posts:
            await message.answer("📭 No posts found")
            return

        titles = extract_post_titles(posts)
        response = "📝 Posts:\n\n" + "\n".join(f"• {title}" for title in titles)

        await message.answer(response)
        logger.info(f"Sent {len(titles)} posts to user {user_id}")

    except Exception as e:
        logger.error(f"Error processing posts for user {user_id}: {e}", exc_info=True)
        await message.answer("❌ Unable to fetch posts. Please try again later.")

@router.message()
async def handle_all_messages(message: Message) -> None:
    logger.info(f"Unknown cmd from {message.from_user.id}")
    await message.answer("Я тебе не зрозумів. Напиши <code>posts</code> або <code>ping</code>.", parse_mode="html")

def create_bot() -> Bot:
    return Bot(token=settings.BOT_TOKEN)