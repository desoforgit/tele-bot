"""Message handler registration utilities."""

from aiogram import Dispatcher

from .start import router as start_router

__all__ = ["register_handlers"]


def register_handlers(dispatcher: Dispatcher) -> None:
    """Register all routers with the provided dispatcher."""

    dispatcher.include_router(start_router)
