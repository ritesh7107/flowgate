"""Health check endpoint demonstrating APIRouter, Depends, and response_model."""

from fastapi import APIRouter, Depends

from app.core.config import Settings, get_settings
from app.schemas.health import HealthResponse

router = APIRouter(tags=["health"])


def _configured_providers(settings: Settings) -> list[str]:
    providers = ["sim-fast", "sim-pro"]
    if settings.gemini_api_key:
        providers.append("gemini")
    if settings.openai_compat_base_url and settings.openai_compat_api_key:
        providers.append("openai_compat")
    return providers


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Check FlowGate service health",
)
def health_check(settings: Settings = Depends(get_settings)) -> HealthResponse:
    """Return service status and which AI providers are configured."""
    return HealthResponse(
        status="ok",
        app=settings.app_name,
        version=settings.app_version,
        configured_providers=_configured_providers(settings),
    )
