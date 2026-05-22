from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from clinic_queue_service.api.router import api_router
from clinic_queue_service.core.config import get_settings
from clinic_queue_service.db.base import Base
from clinic_queue_service.db.session import engine
from clinic_queue_service import models  # noqa: F401
from clinic_queue_service.websocket.queue_ws import router as queue_websocket_router


def create_database_tables() -> None:
    """Create database tables for all imported ORM models.

    This is convenient during early development. In production, Alembic
    migrations should own schema changes so every database change is versioned.
    """
    Base.metadata.create_all(bind=engine)


def create_app() -> FastAPI:
    """Application factory used by ASGI servers and tests."""
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # Browsers block frontend-to-backend calls across different origins unless
    # the API explicitly allows them. Vite runs on 5173 and FastAPI on 8000.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.backend_cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(api_router, prefix=settings.api_v1_prefix)
    app.include_router(queue_websocket_router)
    create_database_tables()

    return app


app = create_app()
