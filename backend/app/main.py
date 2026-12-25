import logging
import time
from contextlib import asynccontextmanager
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.api.routes import router
from app.api.identity import router as identity_router
from app.api.engagement import router as engagement_router
from app.api.commerce_routes import router as commerce_router
from app.api.analytics import router as analytics_router
from app.api.travel_assistant import router as travel_assistant_router
from app.api.intelligence import router as intelligence_router
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.core.security import DbSession
from app.db import engine

settings = get_settings()
configure_logging(settings.log_level)
logger = logging.getLogger("sapartravel.http")


@asynccontextmanager
async def lifespan(_: FastAPI):
    logger.info("api_started", extra={"event": "system.startup"})
    yield
    engine.dispose()
    logger.info("api_stopped", extra={"event": "system.shutdown"})


app = FastAPI(title=settings.app_name, version="2.0.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware, allow_origins=settings.cors_origin_list, allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Idempotency-Key"],
)


@app.exception_handler(RequestValidationError)
async def validation_error(_: Request, exc: RequestValidationError):
    # Never echo request bodies/passwords in validation responses.
    errors = [{"field": ".".join(str(part) for part in error["loc"]), "message": error["msg"]} for error in exc.errors()]
    return JSONResponse(status_code=422, content={"detail": "Проверьте заполненные поля.", "errors": errors})


@app.exception_handler(SQLAlchemyError)
async def database_error(_: Request, exc: SQLAlchemyError):
    logger.error("database_error", extra={"event": "database.error", "error_type": type(exc).__name__})
    return JSONResponse(status_code=503, content={"detail": "Не удалось обработать запрос. Повторите попытку позже."})


@app.middleware("http")
async def request_logging(request: Request, call_next):
    from app.core.logging import request_id_context
    request_id = str(uuid4())
    started = time.perf_counter()
    context_token = request_id_context.set(request_id)
    try:
        response = await call_next(request)
    finally:
        request_id_context.reset(context_token)
    duration_ms = round((time.perf_counter() - started) * 1000, 2)
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    forwarded_proto = request.headers.get("x-forwarded-proto", "").split(",")[0].strip().lower()
    if request.url.scheme == "https" or forwarded_proto == "https":
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    path = request.url.path
    if (
        request.headers.get("Authorization")
        or "/auth/" in path
        or path.startswith(("/health", f"{settings.api_prefix}/health"))
    ):
        response.headers["Cache-Control"] = "no-store"
    elif (
        request.method == "GET"
        and response.status_code == 200
        and "Cache-Control" not in response.headers
        and (
            path in {
                f"{settings.api_prefix}/destinations",
                f"{settings.api_prefix}/categories",
                f"{settings.api_prefix}/experiences",
                f"{settings.api_prefix}/catalog",
                f"{settings.api_prefix}/travel-intelligence",
            }
            or path.startswith(f"{settings.api_prefix}/experiences/")
            or path.startswith(f"{settings.api_prefix}/travel-intelligence/")
        )
    ):
        response.headers["Cache-Control"] = "public, max-age=60, stale-while-revalidate=120"
    logger.info("request_completed", extra={"event": "http.request", "request_id": request_id,
                "duration_ms": duration_ms, "status_code": response.status_code})
    return response


@app.get("/health", include_in_schema=False)
def root_health():
    """Lightweight liveness probe that never wakes the database."""
    return JSONResponse(
        {"status": "ok", "service": "sapartravel-api"},
        headers={"Cache-Control": "no-store"},
    )


@app.get("/health/ready", include_in_schema=False)
def root_health_ready(db: DbSession):
    """Readiness probe verifying PostgreSQL connectivity."""
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        raise HTTPException(503, "База данных временно недоступна.") from None
    return JSONResponse(
        {"status": "ok", "service": "sapartravel-api", "database": "ok"},
        headers={"Cache-Control": "no-store"},
    )


app.include_router(router, prefix=settings.api_prefix)
app.include_router(identity_router, prefix=settings.api_prefix)
app.include_router(engagement_router, prefix=settings.api_prefix)
app.include_router(commerce_router, prefix=settings.api_prefix)
app.include_router(analytics_router, prefix=settings.api_prefix)
app.include_router(travel_assistant_router, prefix=settings.api_prefix)
app.include_router(intelligence_router, prefix=settings.api_prefix)
