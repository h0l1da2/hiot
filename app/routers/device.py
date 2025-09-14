from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.device import CreateDevice, CreateDeviceRes
from app.services.device_service import DeviceService

router = APIRouter()

@router.post("/devices/", response_model=CreateDeviceRes, status_code=status.HTTP_201_CREATED)
async def create_user(device: CreateDevice, db: Session = Depends(get_db)):
    """새 디바이스 생성"""
    device_service = DeviceService(db)
    return await device_service.create_device(device)
