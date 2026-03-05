from app.api.core.llm import get_llm
from app.api.db.chroma_client import get_vectorstore
from app.api.core.prompts import CODE_PROMPT


def _has_indexed_documents(vectorstore) -> bool:
    try:
        result = vectorstore.get(limit=1)
        return bool(result.get("ids"))
    except Exception:
        collection = getattr(vectorstore, "_collection", None)
        return bool(collection and collection.count() > 0)


def answer_query(query: str, repo_id: str):

    # Load vectorstore for this repository
    vectorstore = get_vectorstore(repo_id)

    if not _has_indexed_documents(vectorstore):
        raise ValueError(
            "No indexed documents found for this repository. Run /ingest first."
        )

    # Create retriever
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    # Retrieve relevant documents
    docs = retriever.invoke(query)

    if not docs:
        return {"answer": "No relevant code context found."}

    # Build context
    context = "\n\n".join([doc.page_content for doc in docs])

    # Build prompt
    prompt = CODE_PROMPT.format(
        context=context,
        question=query
    )

    # Call LLM
    llm = get_llm()
    response = llm.invoke(prompt)

    return {
        "answer": response.content,
        "sources": [doc.metadata for doc in docs]
    }