from fastapi import Request, status
from fastapi.responses import JSONResponse

from app.exception.not_found_exception import not_found_exception

async def not_found_exception_handler(request: Request, exc: not_found_exception):
    """NotFoundException 핸들러"""
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "detail": exc.message,
            "path": str(request.url)
        }
    )