from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import fraud

app = FastAPI(
    title="Bilyeoit Chat Risk Detector",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(fraud.router)


@app.get("/health")
def health():
    return {"status": "ok"}
