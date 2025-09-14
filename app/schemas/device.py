from enum import Enum
from typing import Any

from pydantic import BaseModel, Field
from typing import Optional

from app.models.device import DeviceType

class AirconMode(str, Enum):
    COOL = "COOL"
    HEAT = "HEAT"
    DRY = "DRY"
    AUTO = "AUTO"
    FAN = "FAN"

class LightType(str, Enum):
    AUTO = "AUTO"
    MANUAL = "MANUAL"

class CreateDevice(BaseModel):
    name: str = Field(...)
    device_type: DeviceType = Field(...)
    current_status: dict[str, Any]

class CreateDeviceRes(CreateDevice):
    id: int
    name: str
    device_type: DeviceType
    current_status: dict[str, Any]
    is_active: bool

class LightPayload(BaseModel):
    type: LightType = None

class AirConditionerPayload(BaseModel):
    mode: AirconMode = None
    temperature: Optional[int] = None
    fan_speed: Optional[int] = None
    wind_direction: Optional[int] = None
    timer: Optional[int] = None

class ThermometerPayload(BaseModel):
    temperature: Optional[int] = None
