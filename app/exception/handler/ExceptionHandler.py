from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette import status

from app.exception.NotFoundException import NotFoundException

app = FastAPI()

@app.exception_handler(NotFoundException)
async def user_not_found_handler(request: Request, exc: NotFoundException):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": f"'{exc.message}'"}
    )
