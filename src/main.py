from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from helpers.config import get_settings
from models.enums.response_signal import ResponseSignal
from routes.base import base_router
from routes.data import data_router

settings = get_settings()

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)
app.include_router(base_router)
app.include_router(data_router)


@app.exception_handler(Exception)
async def handle_unexpected_error(request: Request, error: Exception):
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"signal": ResponseSignal.INTERNAL_ERROR.value},
    )