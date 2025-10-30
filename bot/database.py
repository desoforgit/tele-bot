"""Database connection pool management."""

from __future__ import annotations

import logging

import asyncpg

logger = logging.getLogger(__name__)


async def create_pool(database_url: str) -> asyncpg.Pool:
    """Create and return a database connection pool.

    Args:
        database_url: PostgreSQL connection URL.

    Returns:
        An asyncpg connection pool.

    Raises:
        Exception: If the pool cannot be created.
    """
    logger.info("Creating database connection pool")
    pool = await asyncpg.create_pool(database_url, min_size=2, max_size=10)
    if pool is None:
        raise Exception("Failed to create database pool")
    logger.info("Database connection pool created successfully")
    return pool


async def close_pool(pool: asyncpg.Pool) -> None:
    """Close the database connection pool.

    Args:
        pool: The connection pool to close.
    """
    logger.info("Closing database connection pool")
    await pool.close()
    logger.info("Database connection pool closed")
