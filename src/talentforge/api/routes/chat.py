from fastapi import APIRouter
from pydantic import BaseModel
from talentforge.workflows.chat_workflow import ChatWorkflow

class ChatRequest(BaseModel):
    query: str

router = APIRouter(
    prefix="/chat",
    tags=["Employee Support"],
)
workflow = ChatWorkflow()

@router.post("/")
def chat(request: ChatRequest):

    response = workflow.execute(request.query)

    return {
        "response": response
    }