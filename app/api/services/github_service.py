from langchain_community.document_loaders import GitLoader
from pathlib import Path
from app.api.core.repo_identity import make_repo_key


def load_repo(repo_url: str, branch="main"):
    repo_key = make_repo_key(repo_url, branch)
    repo_path = Path("./data/repos") / repo_key
    repo_path.parent.mkdir(parents=True, exist_ok=True)

    loader = GitLoader(
        clone_url=repo_url,
        repo_path=str(repo_path),
        branch=branch,
    )

    documents = loader.load()
    print("Loaded files:", len(documents))

    return documents
