from datetime import datetime

from sqlalchemy import Column, String, BIGINT, Boolean, DateTime, JSON, Enum
from app.database import Base

class DeviceType(str, Enum):
    AIRCONDITIONER = "AIRCONDITIONER"
    LIGHT = "LIGHT"
    THERMOMETER = "THERMOMETER"

class Device(Base):
    __tablename__ = "devices"

    id: int = Column(BIGINT, primary_key=True, index=True)
    type: DeviceType = Column(String, nullable=False)
    name: str = Column(String, nullable=False)
    current_status: JSON = Column(String, nullable=False)
    is_active: bool = Column(Boolean, default=False, nullable=False)
    created_at: datetime = Column(DateTime, default=datetime)
