# HIOT FastAPI 프로젝트

FastAPI를 사용한 RESTful API 서버입니다. Python 3.13을 지원합니다.

## 기능

- 사용자 관리 (CRUD)
- 헬스 체크
- SQLAlchemy를 사용한 데이터베이스 연동
- Pydantic을 사용한 데이터 검증
- 비밀번호 해시화

## 프로젝트 구조

```
hiot/
├── app/
│   ├── __init__.py
│   ├── database.py          # 데이터베이스 설정
│   ├── models/              # SQLAlchemy 모델
│   │   ├── __init__.py
│   │   └── user.py
│   ├── schemas/             # Pydantic 스키마
│   │   ├── __init__.py
│   │   └── user.py
│   ├── routers/             # API 라우터
│   │   ├── __init__.py
│   │   ├── health.py
│   │   └── users.py
│   └── services/            # 비즈니스 로직
│       ├── __init__.py
│       └── user_service.py
├── main.py                  # FastAPI 애플리케이션 진입점
├── requirements.txt         # 의존성 목록
├── .gitignore
└── README.md
```

## 설치 및 실행

### 방법 1: Conda 사용 (권장)

```bash
# conda 환경 생성 및 활성화
conda env create -f environment.yml
conda activate hiot
```

### 방법 2: Python venv 사용

```bash
# Python 3.13 가상환경 생성 및 활성화
python3.13 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt
```

### 방법 3: pip로 직접 설치

```bash
# Python 3.13이 설치되어 있다면
pip install -e .
```

### 3. 환경변수 설정 (선택사항)

`.env` 파일을 생성하고 데이터베이스 URL을 설정할 수 있습니다:

```env
DATABASE_URL=sqlite:///./hiot.db
```

### 4. 서버 실행

```bash
# 개발 서버 실행
uvicorn main:app --reload

# 또는 Python으로 직접 실행
python main.py
```

서버가 실행되면 다음 URL에서 API를 확인할 수 있습니다:

- API 문서: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- API 기본 엔드포인트: http://localhost:8000

## API 엔드포인트

### 헬스 체크
- `GET /api/v1/health` - 서버 상태 확인

### 사용자 관리
- `POST /api/v1/users/` - 새 사용자 생성
- `GET /api/v1/users/` - 사용자 목록 조회
- `GET /api/v1/users/{user_id}` - 특정 사용자 조회
- `PUT /api/v1/users/{user_id}` - 사용자 정보 업데이트
- `DELETE /api/v1/users/{user_id}` - 사용자 삭제

## 사용 예시

### 사용자 생성
```bash
curl -X POST "http://localhost:8000/api/v1/users/" \
     -H "Content-Type: application/json" \
     -d '{
       "email": "user@example.com",
       "username": "testuser",
       "password": "password123"
     }'
```

### 사용자 목록 조회
```bash
curl -X GET "http://localhost:8000/api/v1/users/"
```

## 개발

### 테스트 실행
```bash
pytest
```

### 코드 포맷팅
```bash
black .
isort .
```

## 기술 스택

- **Python**: 3.13
- **FastAPI**: 0.115.6+ (웹 프레임워크)
- **SQLAlchemy**: 2.0.36+ (ORM)
- **Pydantic**: 2.10.3+ (데이터 검증)
- **Uvicorn**: 0.32.1+ (ASGI 서버)
- **Passlib**: 1.7.4+ (비밀번호 해시화)
- **Python-dotenv**: 1.0.1+ (환경변수 관리)

## 라이선스

MIT License
