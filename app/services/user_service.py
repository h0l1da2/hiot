from typing import Optional

from sqlalchemy.orm import Session
from app.exception.not_found_exception import not_found_exception
from app.models.user import User
from app.schemas import UserResponse
from app.schemas.user import UserBase
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserService:
    def __init__(self, db: Session):
        self.db = db

    def _verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """비밀번호 검증"""
        return pwd_context.verify(plain_password, hashed_password)

    async def login_user(self, user: UserBase):
        """ 로그인 """
        find_user: Optional[User] = (self.db.query(User)
                                     .filter(User.username == user.username)
                                     .first())
        if not find_user:
            raise not_found_exception()

        is_pwd_valid: bool = self._verify_password(user.password, find_user.username)
        if not is_pwd_valid:
            raise not_found_exception()

        return UserResponse(
            id=find_user.id,
            username=find_user.username,
            is_active=find_user.is_active
        )

