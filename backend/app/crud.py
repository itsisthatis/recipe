from sqlalchemy.orm import Session
from sqlalchemy import select
from .models import Recipe

def upsert_recipes(db: Session, recipes: list[dict]):
    for r in recipes:
        obj = Recipe(
            id=r["id"],
            name=r["name"],
            ingredients=r.get("ingredients") or [],
            instructions=r.get("instructions") or [],
            prepTimeMinutes=r.get("prepTimeMinutes"),
            cookTimeMinutes=r.get("cookTimeMinutes"),
            servings=r.get("servings"),
            difficulty=r.get("difficulty"),
            cuisine=r.get("cuisine"),
            caloriesPerServing=r.get("caloriesPerServing"),
            tags=r.get("tags") or [],
            image=r.get("image"),
            rating=r.get("rating"),
            reviewCount=r.get("reviewCount"),
            mealType=r.get("mealType") or [],
        )
        db.merge(obj)
    db.commit()

def get_recipe_by_id(db: Session, rid: int):
    return db.get(Recipe, rid)

def list_all(db: Session):
    return db.scalars(select(Recipe)).all()