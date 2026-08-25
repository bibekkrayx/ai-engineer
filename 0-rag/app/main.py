from fastapi import FastAPI

from app.routes.query import query_router

app = FastAPI(title="RAG app", description="API for rag", version="0.0.1")

app.include_router(query_router)


@app.get("/test")
def test():
    return {"message": "HI"}
