from talentforge.tools.pdf_tool import PDFTool
from talentforge.tools.resume_parser_tool import ResumeParserTool


class ResumeService:

    def __init__(self):
        self.pdf_tool = PDFTool()
        self.resume_parser = ResumeParserTool()

    def parse_resume(self, pdf_path: str):
        text = self.pdf_tool.read_pdf(pdf_path)
        return self.resume_parser.parse_resume(text.text)