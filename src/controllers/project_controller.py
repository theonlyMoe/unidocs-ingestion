from pathlib import Path

from helpers.config import Settings


class ProjectController:
    def __init__(self, settings: Settings):
        self.storage_dir = Path(settings.FILE_STORAGE_DIR)

    def get_project_dir(self, project_id: str) -> Path:
        return self.storage_dir / project_id

    def create_project_dir(self, project_id: str) -> Path:
        project_dir = self.get_project_dir(project_id)
        project_dir.mkdir(parents=True, exist_ok=True)
        return project_dir