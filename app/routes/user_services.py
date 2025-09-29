from fastapi import APIRouter, Depends
from app.models.user import User
from app.cache.cache_strategies import get_from_cache, set_to_cache

router = APIRouter()

@router.get("/usuarios")
def get_usuarios():
    """
    Endpoint para consultar usuarios y servicios (tipo C)
    Devuelve lista de perfiles y servicios asociados.
    """
    usuarios = [
        {"id": 1, "nombre": "Usuario A", "servicio": "Premium"},
        {"id": 2, "nombre": "Usuario B", "servicio": "Básico"},
    ]
    return usuarios

@router.post("/usuarios")
def crear_usuario(usuario: dict):
    """
    Endpoint para crear un usuario y asignar servicios (tipo C)
    """
    return {"msg": "Usuario creado", "usuario": usuario}
from fastapi import APIRouter, Request
from app.cache.cache_strategies import get_from_cache, set_to_cache

router = APIRouter()

# Ejemplo de endpoint optimizado con cache para tipo C (Servicios de Usuario)
@router.get("/user/profile/{user_id}")
async def get_user_profile(user_id: str, request: Request):
    redis = request.app.state.redis
    cache_key = f"user_profile:{user_id}"
    cached = await get_from_cache(redis, cache_key)
    if cached:
        return {"profile": cached, "cached": True}
    # Simulación de consulta a base de datos
    profile = {"user_id": user_id, "name": "Usuario Genérico", "type": "C"}
    await set_to_cache(redis, cache_key, str(profile))
    return {"profile": profile, "cached": False}
