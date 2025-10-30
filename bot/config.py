"""Application configuration helpers."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class BotSettings:
    """Runtime configuration for the Telegram bot."""

    token: str
    database_url: str

    @classmethod
    def from_env(cls) -> "BotSettings":
        """Create settings from environment variables.

        Raises:
            RuntimeError: If the ``BOT_TOKEN`` or ``DATABASE_URL`` environment variable is missing.
        """

        token = os.getenv("BOT_TOKEN")
        if not token:
            raise RuntimeError(
                "BOT_TOKEN environment variable is required to start the bot."
            )
        
        database_url = os.getenv("DATABASE_URL")
        if not database_url:
            raise RuntimeError(
                "DATABASE_URL environment variable is required to start the bot."
            )
        
        return cls(token=token, database_url=database_url)
