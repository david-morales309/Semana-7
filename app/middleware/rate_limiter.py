from slowapi import Limiter
from slowapi.util import get_remote_address
from fastapi import Request

# Rate limiter universal para tipo C (usuarios frecuentes)
limiter = Limiter(key_func=get_remote_address, default_limits=["20/minute"])

# Middleware de integración para FastAPI

def init_rate_limiter(app):
    app.state.limiter = limiter
    from slowapi.errors import RateLimitExceeded
    from slowapi import _rate_limit_exceeded_handler
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
