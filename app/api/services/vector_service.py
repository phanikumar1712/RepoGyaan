from app.api.core.splitter import get_splitter
from app.api.db.chroma_client import get_vectorstore


def build_vectorstore(documents, repo_id: str):

    splitter = get_splitter()
    split_docs = splitter.split_documents(documents)
    if not split_docs:
        raise ValueError("No documents available to index for this repository.")

    vectorstore = get_vectorstore(repo_id, split_docs)
 
    return vectorstore
