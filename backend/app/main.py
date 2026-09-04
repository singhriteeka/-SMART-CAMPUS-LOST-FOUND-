from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.config.settings import get_settings
from app.database.connection import engine


settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    with engine.connect() as db:
        db.execute(text("SELECT 1"))

    yield

    engine.dispose()


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="Production API for Smart Campus Lost & Found",
    lifespan=lifespan,
)


@app.get("/")
def root():
    return {
        "message": "Smart Campus Lost & Found API",
        "status": "running",
    }


@app.get("/health")
def health_check():
    with engine.connect() as db:
        db.execute(text("SELECT 1"))

    return {
        "status": "healthy",
        "database": "connected",
    }
