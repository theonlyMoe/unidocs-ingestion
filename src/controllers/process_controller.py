from pathlib import Path

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyMuPDFLoader, TextLoader
from langchain_core.documents import Document


class ProcessController:
    def __init__(self, project_dir: Path):
        self.project_dir = project_dir

    def find_file(self, file_id: str) -> Path | None:
        """Return the file path, or None if it is not in the project."""
        file_path = self.project_dir / Path(file_id).name
        if file_path.name != file_id or not file_path.is_file():
            return None
        return file_path

    def load_pages(self, file_path: Path) -> list[Document]:
        """Read the file and return its pages that contain text."""
        if file_path.suffix.lower() == ".pdf":
            loader = PyMuPDFLoader(str(file_path))
        else:
            loader = TextLoader(str(file_path), encoding="utf-8")

        try:
            pages = loader.load()
        except RuntimeError:
            return []
        return [page for page in pages if page.page_content.strip()]

    def split_pages(
        self, pages: list[Document], chunk_size: int, chunk_overlap: int
    ) -> list[dict]:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )
        documents = splitter.split_documents(pages)
        return [
            {
                "order": order,
                "text": document.page_content,
                "metadata": {
                    "source": Path(document.metadata["source"]).name,
                    "page": document.metadata.get("page", 0) + 1,
                },
            }
            for order, document in enumerate(documents, start=1)
        ]