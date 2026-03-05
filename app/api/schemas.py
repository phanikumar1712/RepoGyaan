from pydantic import BaseModel


class RepoRequest(BaseModel):
    repo_url: str
    branch: str = "main"


class QueryRequest(BaseModel):
    query: str
    repo_id: str
