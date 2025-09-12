from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.user import UserBase
from app.services.user_service import UserService

router = APIRouter()

@router.post("/users/")
async def login_user(user: UserBase, db: Session = Depends(get_db)):
    """새 사용자 생성"""
    user_service = UserService(db)
    return await user_service.login_user(user)
