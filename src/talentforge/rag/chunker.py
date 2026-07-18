from langchain_text_splitters import RecursiveCharacterTextSplitter


class Chunker:
    """
    Splits large text into overlapping chunks for RAG indexing.
    """

    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""],
        )

    def split(self, text: str) -> list[str]:
        """
        Split a large document into smaller overlapping chunks.
        """

        if not text:
            return []

        return self.text_splitter.split_text(text)
