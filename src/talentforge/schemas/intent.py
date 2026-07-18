from pydantic import BaseModel

class IntentResult(BaseModel):
    intent: str
    tool: str | None = None
    action: str | None = None
    parameters: dict = {}