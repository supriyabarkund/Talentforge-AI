from langchain_community.tools import DuckDuckGoSearchRun
from .base_tool import BaseTool

class DuckDuckGo(BaseTool):
    SUPPORTED_ACTIONS = {
        
    }
    def __init__(self):
        self.search = DuckDuckGoSearchRun()

    def run(self, query: str) -> str:
        return self.search.run(query)

