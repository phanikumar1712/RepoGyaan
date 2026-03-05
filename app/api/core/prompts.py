from langchain_core.prompts import PromptTemplate



CODE_PROMPT = PromptTemplate(
    template="""
        You are a senior software architect.

Use the provided code context to:
- Explain clearly
- Mention file names
- Provide code snippets
- Describe flow

Context:
{context}

Question:
{question}

    """,

    input_variables=["context","question"]
)
