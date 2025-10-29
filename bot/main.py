"""Entry point for the Telegram bot application."""

from __future__ import annotations

import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from bot.config import BotSettings
from bot.handlers import register_handlers

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


async def main() -> None:
    """Run the Telegram bot."""

    settings = BotSettings.from_env()
    bot = Bot(
        token=settings.token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    dispatcher = Dispatcher()
    register_handlers(dispatcher)

    logger.info("Starting bot polling")
    try:
        await dispatcher.start_polling(bot)
    except Exception:  # pragma: no cover - defensive programming
        logger.exception("Bot polling stopped due to an unexpected error")
        raise


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except RuntimeError as error:  # pragma: no cover - configuration issues
        logger.error("Failed to start bot: %s", error)
        raise SystemExit(1) from error
    except KeyboardInterrupt:  # pragma: no cover
        logger.info("Bot stopped by user")
