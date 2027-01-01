from fastapi import FastAPI

from helpers.config import get_settings
from routes.base import base_router

settings = get_settings()

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)
app.include_router(base_router)