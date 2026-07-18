from dataclasses import dataclass
from pathlib import Path
from pypdf import PdfReader
from talentforge.schemas.pdf import PDFContent, PDFMetadata
from .base_tool import BaseTool

class PDFTool(BaseTool):
    """Provides PDF-related operations."""

    SUPPORTED_ACTIONS = {
        "read_pdf": ("read_pdf", ["file_path"]),
        # "get_page_count": ("get_page_count", ["file_path"]),
        # "extract_page": ("extract_page", ["file_path", "page_number"]),
        # "contains_keyword": ("contains_keyword", ["file_path", "keyword"]),
        # "word_count": ("word_count", ["file_path"]),
        # "is_empty": ("is_empty", ["file_path"]),
        # "get_metadata": ("get_metadata", ["file_path"]),
        # "get_file_name": ("get_file_name", ["file_path"]),
    }
    
    def read_pdf(self, file_path: str) -> PDFContent:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"{file_path} not found.")

        reader = PdfReader(str(path))

        pages = []

        for page in reader.pages:
            text = page.extract_text()
            pages.append(text if text else "")

        metadata = PDFMetadata(
            file_name=path.name,
            file_path=str(path),
            total_pages=len(reader.pages),
        )

        return PDFContent(
            metadata=metadata,
            text="\n".join(pages),
        )

    def get_page_count(self, file_path: str) -> int:
        return len(PdfReader(file_path).pages)

    def extract_page(self, file_path: str, page_number: int) -> str:
        reader = PdfReader(file_path)

        if page_number < 1 or page_number > len(reader.pages):
            raise ValueError("Invalid page number.")

        page = reader.pages[page_number - 1]

        return page.extract_text() or ""

    def contains_keyword(
        self,
        file_path: str,
        keyword: str,
    ) -> bool:

        content = self.read_pdf(file_path)

        return keyword.lower() in content.text.lower()

    def word_count(self, file_path: str) -> int:
        content = self.read_pdf(file_path)

        return len(content.text.split())

    def is_empty(self, file_path: str) -> bool:
        content = self.read_pdf(file_path)

        return len(content.text.strip()) == 0

    def get_metadata(self, file_path: str) -> PDFMetadata:
        return self.read_pdf(file_path).metadata

    def get_file_name(self, file_path: str) -> str:
        return self.get_metadata(file_path).file_name