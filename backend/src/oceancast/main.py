"""Main FastAPI application for OceanCast."""

from fastapi import FastAPI

app = FastAPI(
    title="OceanCast API",
    description="Backend service for OceanCast beach-condition data.",
    version="0.1.0",
)


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Report whether the OceanCast API is running."""

    return {
        "status": "ok",
        "service": "OceanCast API",
    }