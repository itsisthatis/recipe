from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
import logging

from .config import settings
from .logging_config import configure_logging
from .db import SessionLocal, init_db
from . import crud, schemas, search, loader
from .exceptions import NotFoundError, not_found_handler, generic_handler

configure_logging()
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="Orchestrates loading DummyJSON recipes into an in-memory DB and exposes search endpoints.",
)

@app.on_event("startup")
def on_startup():
    init_db()
    logger.info("DB initialized")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Orchestration: bulk load from third-party into in-memory DB ---
@app.post("/admin/load-recipes", summary="Load all recipes from external dataset into in-memory DB")
async def load_recipes(db: Session = Depends(get_db)):
    recipes = await loader.fetch_all_recipes()
    crud.upsert_recipes(db, recipes)
    return {"loaded": len(recipes)}

# List all recipes based on free text search on the recipes name and cuisine
@app.get("/recipes/search", response_model=schemas.SearchResponse, summary="List recipes by free text")
def search_recipes(
    q: str = Query(..., min_length=1, description="Free text query (name & cuisine). 3+ chars"),
    offset: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=1000),
    db: Session = Depends(get_db),
):
    if len(q.strip()) < 3:
        return {"total": 0, "items": []}
    total, ids = search.fts_search(db, q.strip(), offset=offset, limit=limit)
    items = [crud.get_recipe_by_id(db, rid) for rid in ids]
    items = [i for i in items if i]
    return {"total": total, "items": items}


# Find a specific recipe by id
@app.get("/recipes/{recipe_id}", response_model=schemas.RecipeOut, summary="Find a specific recipe by id")
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    rec = crud.get_recipe_by_id(db, recipe_id)
    if not rec:
        raise NotFoundError(f"Recipe {recipe_id} not found")
    return rec

# Exception handlers
app.add_exception_handler(NotFoundError, not_found_handler)
app.add_exception_handler(Exception, generic_handler)