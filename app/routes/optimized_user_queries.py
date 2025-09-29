from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.future import select
from sqlalchemy.exc import NoResultFound
from app.models.database import get_db
from app.models.user import User

router = APIRouter()

@router.get("/user/by-username/{username}")
async def get_user_by_username(username: str, db=Depends(get_db)):
    stmt = select(User).where(User.username == username)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return {"id": user.id, "username": user.username, "email": user.email, "profile_type": user.profile_type}
