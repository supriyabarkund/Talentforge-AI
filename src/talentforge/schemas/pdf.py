from dataclasses import dataclass, field

from typing import Optional

@dataclass(frozen=True)
class PDFMetadata:
    file_name: str
    file_path: str
    total_pages: int

@dataclass(frozen=True)
class PDFContent:
    metadata: PDFMetadata
    text: str