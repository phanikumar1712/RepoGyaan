from fastapi import APIRouter, HTTPException
from app.api.schemas import RepoRequest, QueryRequest
from app.api.core.repo_identity import make_repo_key

router = APIRouter()



@router.get("/")
def working():
    return {
            "status":"working"
        }
        

@router.post("/ingest")
def ingest_repo(request: RepoRequest):
    from app.api.services.github_service import load_repo
    from app.api.services.vector_service import build_vectorstore

    repo_id = make_repo_key(request.repo_url, request.branch)
    documents = load_repo(request.repo_url, request.branch)
    if not documents:
        raise HTTPException(status_code=400, detail="No documents were loaded from the repository.")

    try:
        build_vectorstore(documents, repo_id)
        return {
            "message": "Repository indexed successfully",
            "repo_id": repo_id
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@router.post("/ask")
def ask_question(request: QueryRequest):
    from app.api.services.qa_service import answer_query

    try:
        response = answer_query(request.query, request.repo_id)
        return response
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
