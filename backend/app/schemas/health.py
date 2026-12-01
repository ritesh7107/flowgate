"""Pydantic schemas for root and health endpoints."""

from pydantic import BaseModel


class RootResponse(BaseModel):
    """Metadata returned by `GET /`."""

    app: str
    version: str
    docs_url: str
    health_url: str


class HealthResponse(BaseModel):
    """Service health status returned by `GET /health`."""

    status: str
    app: str
    version: str
    configured_providers: list[str]
