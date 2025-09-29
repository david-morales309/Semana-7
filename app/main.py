from fastapi import FastAPI
from app.cache.redis_config import init_redis
from app.middleware.rate_limiter import init_rate_limiter, limiter
from app.middleware.logging import LoggingMiddleware
from slowapi.middleware import SlowAPIMiddleware

from app.routes.user_services import router as user_services_router
from app.routes.optimized_user_queries import router as optimized_user_queries_router
from monitoring.metrics import router as metrics_router, metrics_middleware

app = FastAPI()

# Inicializar Redis (cache de perfiles y servicios de usuario)
init_redis(app)

# Inicializar rate limiter (servicios frecuentes)
init_rate_limiter(app)
app.add_middleware(SlowAPIMiddleware)

# Agregar middleware de logging
app.add_middleware(LoggingMiddleware)

# Montar rutas optimizadas para servicios de usuario
app.include_router(user_services_router)
app.include_router(optimized_user_queries_router)
app.include_router(metrics_router)

# Middleware de métricas
app.middleware('http')(metrics_middleware)

@app.get("/")
def read_root():
    """
    API optimizada tipo C - Servicios de Usuario
    Incluye caching de perfiles, optimización de DB y monitoreo universal.
    """
    return {"message": "API optimizada tipo C - Servicios de Usuario"}
