"""Handlers for the /start command."""

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

router = Router(name="start-router")


@router.message(CommandStart())
async def handle_start(message: Message) -> None:
    """Respond to the /start command with a welcome message."""

    user_full_name = message.from_user.full_name if message.from_user else "there"
    await message.answer(
        (
            f"Hello, {user_full_name}! 👋\n"
            "I'm a basic Telegram bot powered by aiogram 3.22.0.\n\n"
            "Try /language to select your preferred language."
        )
    )
