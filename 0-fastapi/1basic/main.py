import uvicorn
from fastapi import FastAPI, HTTPException, Query

from data import menu_items
from model import MenuItem, MenuResponse

menu: list[MenuItem] = [MenuItem(**item) for item in menu_items]

app = FastAPI(
    title="Chai FastAPI Project",
    description=("API for chai"),
    version="0.0.1",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)


@app.get("/")
def root():
    return {"message": "Welcome to CHAI API"}


@app.get("/check")
def check():
    return {"message": "OK"}


@app.get("/menu", response_model=MenuResponse)
def get_menu(
    category: str | None = Query(None, description="Filter based on category"),
):
    if category:
        filtered = [item for item in menu if item.category.lower() == category.lower()]
        if not filtered:
            raise HTTPException(
                status_code=404, detail=f"No menu found in category: {category}"
            )
        return MenuResponse(count=len(filtered), items=filtered)
    return MenuResponse(count=len(menu), items=menu)


@app.get("/menu/{item_id}", response_model=MenuResponse)
def get_menu_by_id(item_id: int):
    item = [item for item in menu if item.id == item_id]
    if not item:
        raise HTTPException(status_code=404, detail=f"Menu: {item_id} not found")
    return MenuResponse(count=len(item), items=item)


if __name__ == "__main__":
    uvicorn.run("main:app", host="1127.0.0.1", port=8000, reload=True)
