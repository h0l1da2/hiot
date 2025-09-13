from datetime import datetime

from sqlalchemy import Column, String, BIGINT, Boolean, DateTime
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id: int = Column(BIGINT, primary_key=True, index=True)
    username: str = Column(String, index=True, nullable=False)
    password: str = Column(String, nullable=False)
    is_active: bool = Column(Boolean, default=True)
    token: str = Column(String, index=True, nullable=False)
    created_at: datetime = Column(DateTime, default=datetime)
