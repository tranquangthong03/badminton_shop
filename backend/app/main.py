

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import engine, text
from fastapi import FastAPI, Depends, HTTPException
from contextlib import asynccontextmanager

from app.core.database import settings, get_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()

app = FastAPI(title=settings.app_name, lifespan=lifespan)

@app.get("/health")
async def health(db: AsyncSession = Depends(get_db)):
    try:
        await db.execute(text("SELECT 1"))
    except Exception:
        raise HTTPException(status_code=503, detail="Database Unvailable")
    return {"status: ok", "database: ok"}