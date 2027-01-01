from enum import Enum


class ResponseSignal(str, Enum):
    FILE_UPLOAD_SUCCESS = "file_upload_success"
    FILE_TYPE_NOT_SUPPORTED = "file_type_not_supported"
    FILE_EMPTY = "file_empty"
    FILE_TOO_LARGE = "file_too_large"
    PROCESSING_SUCCESS = "processing_success"
    PROJECT_NOT_FOUND = "project_not_found"
    FILE_NOT_FOUND = "file_not_found"
    NO_READABLE_TEXT = "no_readable_text"
    INVALID_CHUNK_SETTINGS = "invalid_chunk_settings"
    INTERNAL_ERROR = "internal_error"