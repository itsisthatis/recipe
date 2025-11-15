import pytest
from app.db import init_db, SessionLocal
from app import crud
from app.loader import fetch_all_recipes
import asyncio

@pytest.mark.asyncio
async def test_loader_and_persist():
    init_db()
    data = await fetch_all_recipes()
    assert isinstance(data, list)
    assert len(data) > 0
    db = SessionLocal()
    crud.upsert_recipes(db, data)
    all_recipes = crud.list_all(db)
    assert len(all_recipes) == len(data)