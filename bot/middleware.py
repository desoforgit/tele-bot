"""Middleware for database pool access."""

from __future__ import annotations

from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject
from asyncpg import Pool


class DbMiddleware(BaseMiddleware):
    """Middleware to inject database pool into handler data."""

    def __init__(self, pool: Pool) -> None:
        """Initialize the middleware with a database pool.

        Args:
            pool: The asyncpg connection pool to inject into handlers.
        """
        super().__init__()
        self.pool = pool

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        """Inject the pool into handler data.

        Args:
            handler: The next handler in the chain.
            event: The incoming Telegram update event.
            data: The data dictionary passed to handlers.

        Returns:
            The result of calling the next handler.
        """
        data["pool"] = self.pool
        return await handler(event, data)
