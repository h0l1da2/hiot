import logging
from typing import Optional

from sqlalchemy.orm import Session

from app.exception.exception import DuplicateException, NotFoundException, InvalidException
from app.models.device import Device, DeviceType
from app.schemas.device import CreateDeviceRes, CreateDevice, LightPayload, ThermometerPayload, AirConditionerPayload, \
    LightType, AirconMode


class DeviceService:
    def __init__(self, db: Session):
        self.db = db

    async def create_device(self, device: CreateDevice) -> CreateDeviceRes:
        """ 디바이스 생성 """
        find_device: Optional[Device] = (self.db.query(Device)
                                     .filter(
            Device.name == device.name,
            Device.type == device.type
        ).first())

        if find_device:
            logging.error(f"Device {device.name} already exists")
            raise DuplicateException()

        create_device: Device = Device(
            type=device.type,
            name=device.name,
            current_status=device.current_status,
            is_active=False,)

        self.db.add(create_device)

        if device.device_type.LIGHT:
            type = device.current_status["lightType"]
            if type is None:
                logging.error(f"Light type {type} not found")
                raise InvalidException
            try:
                LightType(type=type)
            except TypeError:
                logging.error(f"Light type {type} not found")
                raise InvalidException

        device_res = CreateDeviceRes(
            id = create_device.id,
            name = create_device.name,
            device_type = create_device.type,
            current_status = create_device.current_status,
            is_active = create_device.is_active,
        )
        logging.info(f"Created device {create_device.name} with id {create_device.id }")
        return device_res


# def _create_airconditioner_payload(current_status: dict) -> AirConditionerPayload:
#     """Create AirConditionerPayload from current_status with error handling"""
#     try:
#         # Extract and validate mode
#         mode = None
#         if "mode" in current_status:
#             mode_str = current_status["mode"]
#             if mode_str is not None:
#                 try:
#                     mode = AirconMode(mode_str)
#                 except ValueError:
#                     logging.error(f"Invalid aircon mode: {mode_str}")
#                     raise ValueError(f"Invalid aircon mode: {mode_str}")
#
#         # Extract and validate temperature
#         temperature = None
#         if "temperature" in current_status:
#             temp_value = current_status["temperature"]
#             if temp_value is not None:
#                 if not isinstance(temp_value, int):
#                     logging.error(f"Temperature must be int, got {type(temp_value)}: {temp_value}")
#                     raise TypeError(f"Temperature must be int, got {type(temp_value)}")
#                 temperature = temp_value
#
#         # Extract and validate fan_speed
#         fan_speed = None
#         if "fan_speed" in current_status:
#             fan_value = current_status["fan_speed"]
#             if fan_value is not None:
#                 if not isinstance(fan_value, int):
#                     logging.error(f"Fan speed must be int, got {type(fan_value)}: {fan_value}")
#                     raise TypeError(f"Fan speed must be int, got {type(fan_value)}")
#                 fan_speed = fan_value
#
#         # Extract and validate wind_direction
#         wind_direction = None
#         if "wind_direction" in current_status:
#             wind_value = current_status["wind_direction"]
#             if wind_value is not None:
#                 if not isinstance(wind_value, int):
#                     logging.error(f"Wind direction must be int, got {type(wind_value)}: {wind_value}")
#                     raise TypeError(f"Wind direction must be int, got {type(wind_value)}")
#                 wind_direction = wind_value
#
#         # Extract and validate timer
#         timer = None
#         if "timer" in current_status:
#             timer_value = current_status["timer"]
#             if timer_value is not None:
#                 if not isinstance(timer_value, int):
#                     logging.error(f"Timer must be int, got {type(timer_value)}: {timer_value}")
#                     raise TypeError(f"Timer must be int, got {type(timer_value)}")
#                 timer = timer_value
#
#         return AirConditionerPayload(
#             mode=mode,
#             temperature=temperature,
#             fan_speed=fan_speed,
#             wind_direction=wind_direction,
#             timer=timer
#         )
#
#     except Exception as e:
#         logging.error(f"Failed to create AirConditionerPayload: {str(e)}")
#         raise


def get_current_status(device: CreateDevice) -> str:
    match device.device_type:
        case DeviceType.LIGHT:
            lightTypeStr = device.current_status.get("lightType")
            try:
                return LightType(lightTypeStr)
            except ValueError:
                logging.error(f"Invalid light type {lightTypeStr}")
                raise DuplicateException

        # case DeviceType.THERMOMETER:
        #     temperature: int = device.current_status.get("temperature")
        #     return ThermometerPayload(temperature=temperature)
        #
        # case DeviceType.AIRCONDITIONER:
        #     return _create_airconditioner_payload(device.current_status)
        # case _:
        #     logging.error(f"Unknown device type: {device.device_type}")
        #     raise NotFoundException()