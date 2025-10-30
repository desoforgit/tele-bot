"""Handlers for language selection."""

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, Message
from asyncpg import Pool

router = Router(name="language-router")


@router.message(Command("language"))
async def handle_language_command(message: Message, pool: Pool) -> None:
    """Show language selection buttons.

    Args:
        message: The incoming message.
        pool: The database connection pool (injected by middleware).
    """
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en"),
                InlineKeyboardButton(text="🇪🇸 Spanish", callback_data="lang_es"),
            ],
            [
                InlineKeyboardButton(text="🇫🇷 French", callback_data="lang_fr"),
                InlineKeyboardButton(text="🇩🇪 German", callback_data="lang_de"),
            ],
        ]
    )
    
    await message.answer(
        "Please select your preferred language:",
        reply_markup=keyboard,
    )


@router.callback_query(F.data.startswith("lang_"))
async def callback_language_handler(callback: CallbackQuery, pool: Pool) -> None:
    """Handle language selection from callback query.

    Args:
        callback: The callback query from button click.
        pool: The database connection pool (injected by middleware).
    """
    if not callback.data:
        await callback.answer("Invalid selection")
        return

    language_code = callback.data.split("_")[1]
    language_names = {
        "en": "English",
        "es": "Spanish",
        "fr": "French",
        "de": "German",
    }
    
    language_name = language_names.get(language_code, "Unknown")
    
    if callback.message:
        await callback.message.edit_text(
            f"✅ Language set to: {language_name}"
        )
    
    await callback.answer(f"Selected: {language_name}")
