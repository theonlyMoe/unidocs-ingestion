import re
from pathlib import Path
from uuid import uuid4

import aiofiles
from fastapi import UploadFile

from helpers.config import Settings
from models.enums.response_signal import ResponseSignal

BYTES_IN_MB = 1024 * 1024
EXTENSIONS = {"application/pdf": ".pdf", "text/plain": ".txt"}


class DataController:
    def __init__(self, settings: Settings):
        self.settings = settings

    def find_file_error(self, file: UploadFile) -> ResponseSignal | None:
        """Return the problem with the file, or None if it is valid."""
        if file.content_type not in self.settings.FILE_ALLOWED_TYPES:
            return ResponseSignal.FILE_TYPE_NOT_SUPPORTED

        extension = Path(file.filename).suffix.lower()
        if extension != EXTENSIONS.get(file.content_type):
            return ResponseSignal.FILE_TYPE_NOT_SUPPORTED

        if file.size == 0:
            return ResponseSignal.FILE_EMPTY

        if file.size > self.settings.FILE_MAX_SIZE_MB * BYTES_IN_MB:
            return ResponseSignal.FILE_TOO_LARGE

        return None

    def create_file_id(self, filename: str) -> str:
        """Add a random prefix so two files never share a name."""
        clean_name = re.sub(r"[^\w.-]", "_", Path(filename).name)
        return f"{uuid4().hex[:12]}_{clean_name}"

    async def save_file(self, file: UploadFile, project_dir: Path) -> str:
        """Save the file piece by piece and return its new ID."""
        file_id = self.create_file_id(file.filename)
        async with aiofiles.open(project_dir / file_id, "wb") as target:
            while piece := await file.read(self.settings.FILE_READ_SIZE_BYTES):
                await target.write(piece)
        return file_id