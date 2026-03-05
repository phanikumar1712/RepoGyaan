from langchain_chroma import Chroma
from pathlib import Path
from app.api.services.embedding_service import get_embeddings


def _document_ids(documents, repo_id: str):
    ids = []
    for index, doc in enumerate(documents):
        doc_id = getattr(doc, "id", None)
        if not doc_id:
            doc_id = f"{repo_id}:{index}"
        ids.append(str(doc_id))
    return ids


def get_vectorstore(repo_id: str, documents=None):
    persist_directory = Path("./data/vectorstore") / repo_id
    persist_directory.mkdir(parents=True, exist_ok=True)

    embeddings = get_embeddings()

    if documents is not None:
        ids = _document_ids(documents, repo_id)
        return Chroma.from_documents(
            documents,
            ids=ids,
            embedding=embeddings,
            persist_directory=str(persist_directory)
        )
    
    return Chroma(
        persist_directory=str(persist_directory),
        embedding_function=embeddings
    )
