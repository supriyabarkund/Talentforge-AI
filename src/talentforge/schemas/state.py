from typing import TypedDict, Any, Optional
from talentforge.schemas.approval_request import ApprovalRequest

class HRAgentState(TypedDict):
    query: str
    intent: str
    tool_name: str
    action: str
    tool_result: str
    retrieved_memory: str
    response: str
    parameters: dict[str, Any]

    approval_required: bool
    approval_request_id: Optional[str]
    approval_request: Optional[ApprovalRequest]
    approval_status: Optional[str]