from pydantic import BaseModel, Field


class ProcessRequest(BaseModel):
    file_id: str
    chunk_size: int | None = Field(default=None, gt=0)
    chunk_overlap: int | None = Field(default=None, ge=0)