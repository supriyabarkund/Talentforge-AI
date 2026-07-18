from talentforge.tools.pdf_tool import PDFTool
from talentforge.tools.resume_parser_tool import ResumeParserTool
tool = PDFTool()
resume_parser = ResumeParserTool()
text = tool.read_pdf("resume.pdf")
print(text.text)

resume_parsertext = resume_parser.parse_resume(text.text)
print(resume_parsertext)