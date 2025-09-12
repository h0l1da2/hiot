from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.exception.not_found_exception import not_found_exception
from app.routers import health, users
from app.database import engine
from app import models
from app.handler.exception_hanlder import not_found_exception_handler

# 데이터베이스 테이블 생성
models.User.metadata.create_all(bind=engine)

app = FastAPI(
    title="HIOT API",
    description="FastAPI 프로젝트",
    version="1.0.0"
)

# 예외 핸들러 등록
app.add_exception_handler(not_found_exception, not_found_exception_handler)

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 프로덕션에서는 특정 도메인으로 제한
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 라우터 등록
app.include_router(health.router, prefix="/api/v1", tags=["health"])
app.include_router(users.router, prefix="/api/v1", tags=["users"])

@app.get("/")
async def root():
    return {"message": "hello HIOT!!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
