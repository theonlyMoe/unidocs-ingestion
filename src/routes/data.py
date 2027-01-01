from typing import Annotated

from fastapi import APIRouter, Depends, Path, UploadFile, status
from fastapi.responses import JSONResponse

from controllers.data_controller import DataController
from controllers.project_controller import ProjectController
from helpers.config import Settings, get_settings
from models.enums.response_signal import ResponseSignal

data_router = APIRouter(prefix="/api/v1/data", tags=["data"])

ProjectId = Annotated[str, Path(pattern=r"^[A-Za-z0-9_-]+$")]


def error_response(status_code: int, signal: ResponseSignal) -> JSONResponse:
    return JSONResponse(
        status_code=status_code, content={"signal": signal.value}
    )


@data_router.post("/upload/{project_id}")
async def upload_file(
    project_id: ProjectId,
    file: UploadFile,
    settings: Settings = Depends(get_settings),
):
    data_controller = DataController(settings)

    error = data_controller.find_file_error(file)
    if error:
        return error_response(status.HTTP_400_BAD_REQUEST, error)

    project_dir = ProjectController(settings).create_project_dir(project_id)
    file_id = await data_controller.save_file(file, project_dir)

    return {
        "signal": ResponseSignal.FILE_UPLOAD_SUCCESS.value,
        "project_id": project_id,
        "file_id": file_id,
        "size_bytes": file.size,
    }