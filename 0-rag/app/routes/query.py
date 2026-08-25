from dotenv import load_dotenv
from fastapi import APIRouter, Query
from langchain_community.embeddings import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

load_dotenv()
query_router = APIRouter()

openai_client = OpenAI()

embedding_model = OpenAIEmbeddings(model="text-embedding-3-large")

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=embedding_model,
    collection_name="or_collection",
    url="http://localhost:6333",
)


@query_router.get("/query")
def get_answer(query: str = Query()):
    search_results = vector_db.similarity_search(query=query)

    context = " ".join(
        [
            f"[Page {result.metadata.get('page_number', 'unknown')}] {result.page_content}"
            for result in search_results
        ]
    )

    SYSTEM_PROMPT = f"""
        yor are  a helpful assistant that answers question based on provided context.
        if the context does not contain answer, respond "I don't know." 
        Also include the page number
        {context}
    """

    response = openai_client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query},
        ],
    )

    return {
        "success": True,
        "query": query,
        "answer": response.choices[0].message.content,
    }


@query_router.get("/question")
def get_question(query: str = Query(..., min_length=1)):
    # 1. Search relevant chunks from Qdrant
    search_results = vector_db.similarity_search(
        query=query,
        k=5,
    )

    # 2. Build context
    context = "\n\n".join(
        f"[Page {result.metadata.get('page_number', 'unknown')}]\n{result.page_content}"
        for result in search_results
    )

    # 3. Ask the LLM using the retrieved context
    response = openai_client.responses.create(
        model="gpt-5-mini",
        instructions=(
            "You are a helpful assistant that answers questions "
            "using only the provided context. "
            "If the context does not contain the answer, say exactly: "
            '"I don\'t know." '
            "When the answer is available, include the relevant page number."
        ),
        input=f"""
        
        Context:
        {context}

        Question:
        {query}
""",
    )

    # 4. Return response
    return {
        "success": True,
        "query": query,
        "answer": response.output_text,
    }
