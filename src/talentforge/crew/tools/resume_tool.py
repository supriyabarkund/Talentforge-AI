from crewai.tools import BaseTool

from talentforge.tools.resume_parser_tool import ResumeParserTool

class ResumeCrewTool(BaseTool):

    name: str = "Resume Parser"

    description: str = "Extract skills, experience and education."

    def _run(self, resume: str):

        parser = ResumeParserTool()

        return parser.parse_resume(resume)