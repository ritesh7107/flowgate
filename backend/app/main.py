"""FastAPI application factory and root entrypoint."""

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import Settings, get_settings
from app.routers import chat, health
from app.schemas.health import RootResponse


def create_app() -> FastAPI:
    """Construct and configure the FastAPI ASGI application."""
    settings = get_settings()

    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(health.router)
    application.include_router(chat.router, prefix=settings.api_v1_prefix)

    @application.get("/", response_model=RootResponse, tags=["root"])
    def root(app_settings: Settings = Depends(get_settings)) -> RootResponse:
        return RootResponse(
            app=app_settings.app_name,
            version=app_settings.app_version,
            docs_url="/docs",
            health_url="/health",
        )

    return application


app = create_app()
