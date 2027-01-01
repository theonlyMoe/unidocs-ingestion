from typing import Annotated

from fastapi import APIRouter, Depends, Path, UploadFile, status
from fastapi.responses import JSONResponse

from controllers.data_controller import DataController
from controllers.process_controller import ProcessController
from controllers.project_controller import ProjectController
from helpers.config import Settings, get_settings
from models.enums.response_signal import ResponseSignal
from routes.schemes.data import ProcessRequest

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


@data_router.post("/process/{project_id}")
def process_file(
    project_id: ProjectId,
    request: ProcessRequest,
    settings: Settings = Depends(get_settings),
):
    chunk_size = request.chunk_size
    if chunk_size is None:
        chunk_size = settings.DEFAULT_CHUNK_SIZE

    chunk_overlap = request.chunk_overlap
    if chunk_overlap is None:
        chunk_overlap = settings.DEFAULT_CHUNK_OVERLAP

    if chunk_overlap >= chunk_size:
        return error_response(
            status.HTTP_422_UNPROCESSABLE_ENTITY,
            ResponseSignal.INVALID_CHUNK_SETTINGS,
        )

    project_dir = ProjectController(settings).get_project_dir(project_id)
    if not project_dir.is_dir():
        return error_response(
            status.HTTP_404_NOT_FOUND, ResponseSignal.PROJECT_NOT_FOUND
        )

    process_controller = ProcessController(project_dir)
    file_path = process_controller.find_file(request.file_id)
    if file_path is None:
        return error_response(
            status.HTTP_404_NOT_FOUND, ResponseSignal.FILE_NOT_FOUND
        )

    pages = process_controller.load_pages(file_path)
    if not pages:
        return error_response(
            status.HTTP_400_BAD_REQUEST, ResponseSignal.NO_READABLE_TEXT
        )

    chunks = process_controller.split_pages(pages, chunk_size, chunk_overlap)

    return {
        "signal": ResponseSignal.PROCESSING_SUCCESS.value,
        "project_id": project_id,
        "file_id": request.file_id,
        "chunk_count": len(chunks),
        "chunks": chunks,
    }