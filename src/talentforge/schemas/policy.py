from pydantic import BaseModel

class PolicyDirectoryRequest(BaseModel):
    directory: str


class ReindexRequest(BaseModel):
    directory: str