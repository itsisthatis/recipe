from app.db import init_db, SessionLocal
from app import crud, search

def test_search_index_basic():
    init_db()
    db = SessionLocal()
    crud.upsert_recipes(db, [
        {"id": 1, "name": "Pasta Primavera", "cuisine": "Italian", "ingredients": [], "instructions": [], "tags": [], "mealType": []},
        {"id": 2, "name": "Sushi Roll", "cuisine": "Japanese", "ingredients": [], "instructions": [], "tags": [], "mealType": []},
    ])
    total, ids = search.fts_search(db, "Italian", 0, 10)
    assert total >= 1
    assert 1 in ids