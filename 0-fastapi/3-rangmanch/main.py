from contextlib import asynccontextmanager
from fastapi import  FastAPI

from database import create_tables
from routes.reviews import router as reviews_routes


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    print("DB table created")
    yield
    # Shutdown clean up
    print("Closing app")
app = FastAPI(
    title="Rangmanch API",
    lifespan=lifespan
)

app.include_router(reviews_routes)

@app.get("/")
def root():
    return {"status": "OK"}