from fastapi import FastAPI, Depends, HTTPException, status
from contextlib import asynccontextmanager
from sqlalchemy.orm import Session
from sqlalchemy import text
from alembic.config import Config
from alembic import command

from src.database import get_db, engine
from src.logger import logger

def run_migrations():
    logger.info("Checking and applying database migrations...")
    try:
        alembic_cfg = Config("alembic.ini")
        command.upgrade(alembic_cfg, "head")
        logger.info("Database migrations applied successfully.")
    except Exception as e:
        logger.error(f"Failed to apply migrations: {e}")
        raise e

@asynccontextmanager
async def lifespan(app: FastAPI):
    # STARTUP
    logger.info("Application starting up...")
    run_migrations()
    yield
    
    # SHUTDOWN
    logger.info("SIGTERM received. Starting graceful shutdown...")
    engine.dispose()
    logger.info("All database connections closed. Application stopped.")

app = FastAPI(lifespan=lifespan, title="Metallurgy API")


@app.get("/health", tags=["System"])
def health_check(db: Session = Depends(get_db)):
    """Dependency-Aware Health Check (Вимога Фази 2)"""
    try:
        db.execute(text("SELECT 1"))
        return {"status": "UP", "database": "connected"}
    except Exception as e:
        logger.error(f"Health check failed: DB is unreachable. Error: {e}")

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Service Unavailable: Database connection failed"
        )
