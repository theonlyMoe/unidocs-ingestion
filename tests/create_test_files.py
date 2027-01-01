"""Create the files used by the Postman collection.

Postman looks for files in its working directory, which is
Postman/files in the user folder unless it was changed in the settings.
"""
import os
import sys
from pathlib import Path

import fitz

BYTES_IN_MB = 1024 * 1024
DEFAULT_FOLDER = Path.home() / "Postman" / "files"

ENGLISH_TEXT = (
    "A retrieval system splits long documents into small chunks. "
    "Each chunk is indexed and can be returned as an answer. "
)
ARABIC_TEXT = (
    "يقسم نظام الاسترجاع المستندات الطويلة إلى أجزاء صغيرة. "
    "ويمكن إرجاع كل جزء كإجابة عن سؤال الطالب. "
)


def create_pdf(path: Path, page_count: int, image_bytes: int = 0) -> None:
    document = fitz.open()
    for number in range(1, page_count + 1):
        page = document.new_page()
        text = f"Page {number}. " + ENGLISH_TEXT * 20
        page.insert_textbox(fitz.Rect(50, 50, 545, 500), text)
        if image_bytes:
            # Random pixels cannot be compressed, so the file size is real.
            side = int((image_bytes / page_count / 3) ** 0.5)
            pixels = fitz.Pixmap(
                fitz.csRGB, side, side, os.urandom(side * side * 3), False
            )
            page.insert_image(fitz.Rect(50, 520, 250, 720), pixmap=pixels)
    document.save(path, deflate=True)


def main() -> None:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FOLDER
    folder.mkdir(parents=True, exist_ok=True)

    create_pdf(folder / "sample.pdf", page_count=3)
    create_pdf(folder / "5mb.pdf", page_count=50, image_bytes=5 * BYTES_IN_MB)
    (folder / "arabic.txt").write_text(ARABIC_TEXT * 15, encoding="utf-8")
    (folder / "empty.txt").write_bytes(b"")
    (folder / "too_large.txt").write_bytes(b"a" * (11 * BYTES_IN_MB))
    (folder / "damaged.pdf").write_bytes(b"This is not a real PDF file.")
    fitz.Pixmap(fitz.csRGB, 10, 10, bytes(300), False).save(
        folder / "image.png"
    )

    for path in sorted(folder.iterdir()):
        print(f"{path.name}: {path.stat().st_size:,} bytes")
    print(f"Files are ready in {folder}")


if __name__ == "__main__":
    main()
