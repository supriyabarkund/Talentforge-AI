from pathlib import Path

from fastapi import APIRouter, UploadFile, File, HTTPException
from talentforge.core.config import Settings
from talentforge.rag.policy_indexer import PolicyIndexer
from talentforge.schemas.policy import PolicyDirectoryRequest, ReindexRequest

router = APIRouter(
    prefix="/admin/policies",
    tags=["HR Admin Policy"]
)

indexer = PolicyIndexer()
policy_directory = Path(Settings.POLICY_DIR)

@router.post("/upload")
async def upload_policy(
    file: UploadFile = File(...)
):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    if not policy_directory.exists():
        raise FileNotFoundError(f"Policy directory not found: {policy_directory}")

    destination = policy_directory / file.filename

    with open(destination, "wb") as f:
        f.write(await file.read())

    indexer.index_policy(destination)

    return {
        "message": "Policy uploaded successfully.",
        "file": file.filename
    }


@router.post("/upload-directory")
def upload_directory(
    request: PolicyDirectoryRequest
):

    path = Path(request.directory)

    if not path.exists():
        raise HTTPException(
            status_code=404,
            detail="Directory not found."
        )

    indexer.index_directory(path)

    return {
        "message": "Directory indexed successfully."
    }

@router.get("")
def list_policies():

    result = indexer.list_policies()

    files = sorted({
        m["file"]
        for m in result.get("metadatas", [])
        if m and "file" in m
    })

    return {
        "policies": files
    }
    
@router.delete("/{filename}")
def delete_policy(filename: str):

    deleted_chunks = indexer.delete_policy(filename)

    return {
        "deleted": filename,
        "chunks": deleted_chunks,
    }
    
@router.post("/policy-reindex")
def reindex(request: ReindexRequest):

    indexer.reindex(Path(request.directory))

    return {
        "message": "Knowledge base rebuilt successfully."
    }