from pathlib import Path

from talentforge.memory.memory_manager import MemoryManager
from talentforge.rag.chunker import Chunker
from talentforge.tools.pdf_tool import PDFTool


class PolicyIndexer:

    def __init__(self):

        self.pdf_tool = PDFTool()

        self.chunker = Chunker()

        self.memory = MemoryManager()

    def index_policy(self, pdf_path: Path):
        #self.memory.delete_policy(pdf_path.name) # if same file uplaoded twice, delete it first

        print(f"Indexing {pdf_path.name}")

        text = self.pdf_tool.read_pdf(pdf_path)

        chunks = self.chunker.split(text.text)

        policy_name = pdf_path.stem.replace("_", " ")

        for index, chunk in enumerate(chunks):
            chunk = chunk.strip()

            if not chunk:
                continue

            self.memory.remember_policy(
                doc_id=f"{pdf_path.stem}-{index}",
                text=chunk,
                policy_name=policy_name,
                source=pdf_path.name,
                chunk=index,
            )

        print(f"Stored {len(chunks)} chunks")

    def index_directory(self, directory: Path):

        pdf_files = sorted(directory.glob("*.pdf"))

        if not pdf_files:
            print("No policy PDFs found.")
            return

        for pdf in pdf_files:
            self.index_policy(pdf)

        print(f"\nIndexed {len(pdf_files)} policy documents.")
        
    def list_policies(self):

        return self.memory.list_policies()
    
    def delete_policy(self, filename: str):

        return self.memory.delete_policy(filename)
    
    def reindex(self, directory: Path):

        self.memory.delete_all_policies()

        self.index_directory(directory)