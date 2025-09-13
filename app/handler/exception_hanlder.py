from fastapi import Request, status
from fastapi.responses import JSONResponse

from app.exception.exception import NotFoundException, DuplicateException, InvalidException


async def not_found_exception_handler(request: Request, exc: NotFoundException):
    """NotFoundException 핸들러"""
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "detail": exc.message,
            "path": str(request.url)
        }
    )

async def duplicate_exception_handler(request: Request, exc: DuplicateException):
    """DuplicateException 핸들러"""
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={
            "detail": exc.message,
            "path": str(request.url)
        }
    )

async def invalid_exception_handler(request: Request, exc: InvalidException):
    """InvalidException 핸들러"""
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "detail": exc.message,
            "path": str(request.url)
        }
    )