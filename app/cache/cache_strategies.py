from fastapi import Request
from typing import Any

async def get_from_cache(redis, key: str):
    value = await redis.get(key)
    return value

async def set_to_cache(redis, key: str, value: Any, expire: int = 60):
    await redis.set(key, value, ex=expire)

async def invalidate_cache(redis, key: str):
    await redis.delete(key)
