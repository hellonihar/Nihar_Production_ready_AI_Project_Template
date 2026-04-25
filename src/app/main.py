from fastapi import FastAPI
from src.app.config import settings
from loguru import logger

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)

@app.on_event("startup")
async def startup_event():
    logger.info(f"Starting {settings.APP_NAME}...")

@app.get("/")
async def root():
    return {"message": "Welcome to the AI Project API", "status": "online"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
