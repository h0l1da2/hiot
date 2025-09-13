import logging
from typing import Optional

from sqlalchemy.orm import Session
from app.exception.exception import NotFoundException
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
            logging.error(f"User {user.username} not found")
            raise NotFoundException()

        is_pwd_valid: bool = self._verify_password(user.password, find_user.username)
        if not is_pwd_valid:
            logging.error(f"User {user.username} doesn't exist")
            raise NotFoundException()

        user_res = UserResponse(
            id=find_user.id,
            username=find_user.username,
            is_active=find_user.is_active
        )

        logging.info(f"User {user.username} logged in successfully")
        return user_res

