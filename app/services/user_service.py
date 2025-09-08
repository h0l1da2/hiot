from sqlalchemy.orm import Session
from sqlalchemy import and_
from typing import List, Optional
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserService:
    def __init__(self, db: Session):
        self.db = db

    def _hash_password(self, password: str) -> str:
        """비밀번호 해시화"""
        return pwd_context.hash(password)

    def _verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """비밀번호 검증"""
        return pwd_context.verify(plain_password, hashed_password)

    async def create_user(self, user: UserCreate) -> User:
        """새 사용자 생성"""
        # 이메일 중복 체크
        existing_user = self.db.query(User).filter(User.email == user.email).first()
        if existing_user:
            raise ValueError("이미 존재하는 이메일입니다.")
        
        # 사용자명 중복 체크
        existing_username = self.db.query(User).filter(User.username == user.username).first()
        if existing_username:
            raise ValueError("이미 존재하는 사용자명입니다.")

        hashed_password = self._hash_password(user.password)
        db_user = User(
            email=user.email,
            username=user.username,
            hashed_password=hashed_password
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    async def get_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        """사용자 목록 조회"""
        return self.db.query(User).offset(skip).limit(limit).all()

    async def get_user(self, user_id: int) -> Optional[User]:
        """특정 사용자 조회"""
        return self.db.query(User).filter(User.id == user_id).first()

    async def get_user_by_email(self, email: str) -> Optional[User]:
        """이메일로 사용자 조회"""
        return self.db.query(User).filter(User.email == email).first()

    async def update_user(self, user_id: int, user_update: UserUpdate) -> Optional[User]:
        """사용자 정보 업데이트"""
        db_user = self.db.query(User).filter(User.id == user_id).first()
        if not db_user:
            return None

        update_data = user_update.dict(exclude_unset=True)
        
        # 비밀번호가 포함된 경우 해시화
        if "password" in update_data:
            update_data["hashed_password"] = self._hash_password(update_data.pop("password"))

        # 이메일 중복 체크
        if "email" in update_data:
            existing_user = self.db.query(User).filter(
                and_(User.email == update_data["email"], User.id != user_id)
            ).first()
            if existing_user:
                raise ValueError("이미 존재하는 이메일입니다.")

        # 사용자명 중복 체크
        if "username" in update_data:
            existing_username = self.db.query(User).filter(
                and_(User.username == update_data["username"], User.id != user_id)
            ).first()
            if existing_username:
                raise ValueError("이미 존재하는 사용자명입니다.")

        for field, value in update_data.items():
            setattr(db_user, field, value)

        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    async def delete_user(self, user_id: int) -> bool:
        """사용자 삭제"""
        db_user = self.db.query(User).filter(User.id == user_id).first()
        if not db_user:
            return False

        self.db.delete(db_user)
        self.db.commit()
        return True

