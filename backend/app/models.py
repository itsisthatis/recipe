from sqlalchemy import Column, Integer, String, Float, Text
from sqlalchemy.dialects.sqlite import JSON as SQLITE_JSON
from .db import Base

# For maximum portability, storing lists as JSON TEXT
JSON = SQLITE_JSON

class Recipe(Base):
    __tablename__ = "recipes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(512), nullable=False, index=True)
    ingredients = Column(JSON, nullable=False, default=list)
    instructions = Column(JSON, nullable=False, default=list)
    prepTimeMinutes = Column(Integer, nullable=True)
    cookTimeMinutes = Column(Integer, nullable=True, index=True)
    servings = Column(Integer, nullable=True)
    difficulty = Column(String(64), nullable=True)
    cuisine = Column(String(256), nullable=True, index=True)
    caloriesPerServing = Column(Integer, nullable=True)
    tags = Column(JSON, nullable=False, default=list)
    image = Column(Text, nullable=True)
    rating = Column(Float, nullable=True)
    reviewCount = Column(Integer, nullable=True)
    mealType = Column(JSON, nullable=False, default=list)