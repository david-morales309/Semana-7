import redis.asyncio as aioredis
from fastapi import FastAPI

REDIS_URL = "redis://localhost:6379"

async def get_redis():
    try:
        return await aioredis.from_url(REDIS_URL, decode_responses=True)
    except Exception as e:
        print(f"[Redis] No se pudo conectar: {e}. Continuando sin caché.")
        return None

# Inicialización para FastAPI

def init_redis(app: FastAPI):
    @app.on_event("startup")
    async def startup():
        app.state.redis = await get_redis()

    @app.on_event("shutdown")
    async def shutdown():
        redis = getattr(app.state, "redis", None)
        if redis:
            try:
                await redis.close()
            except Exception:
                pass
