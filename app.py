"""
app.py — 빌려잇 AI 서버 통합 진입점

실행:
    uvicorn app:app --host 0.0.0.0 --port 8000 --reload

포함된 기능:
    - 렌탈가 예측    POST /predict/from_tags
    - 보증금 예측    POST /predict/deposit
    - 유사 상품 추천 POST /recommend/similar
    - 사기 탐지      POST /fraud/analyze
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from models.price_model   import load_price_model
from models.deposit_model import load_deposit_model

from routers.price_router     import router as price_router
from routers.deposit_router   import router as deposit_router
from routers.recommend_router import router as recommend_router
from routers.fraud_router     import router as fraud_router

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_price_model()
    load_deposit_model()
    yield


app = FastAPI(
    title="빌려잇 AI 서버",
    description="렌탈가 예측 + 보증금 예측 + 유사 상품 추천 + 사기 탐지",
    version="2.0.0",
    lifespan=lifespan,
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    print("VALIDATION ERROR:", exc.errors())
    return JSONResponse(status_code=422, content={"detail": exc.errors()})


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(price_router)
app.include_router(deposit_router)
app.include_router(recommend_router)
app.include_router(fraud_router)


@app.get("/health", tags=["운영"])
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)