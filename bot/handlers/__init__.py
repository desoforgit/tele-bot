"""Message handler registration utilities."""

from aiogram import Dispatcher

from .language import router as language_router
from .start import router as start_router

__all__ = ["register_handlers"]


def register_handlers(dispatcher: Dispatcher) -> None:
    """Register all routers with the provided dispatcher."""

    dispatcher.include_router(start_router)
    dispatcher.include_router(language_router)
