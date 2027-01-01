from fastapi import APIRouter, Depends

from helpers.config import Settings, get_settings

base_router = APIRouter(prefix="/api/v1", tags=["base"])


@base_router.get("/welcome")
def welcome(settings: Settings = Depends(get_settings)):
    return {
        "app_name": settings.APP_NAME,
        "app_version": settings.APP_VERSION,
    }