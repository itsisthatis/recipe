from pydantic import BaseModel, Field, HttpUrl, conint, confloat
from typing import List, Optional

#DB Schema
class RecipeBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=512)
    ingredients: List[str] = []
    instructions: List[str] = []
    prepTimeMinutes: Optional[conint(ge=0)] = None
    cookTimeMinutes: Optional[conint(ge=0)] = None
    servings: Optional[conint(ge=1)] = None
    difficulty: Optional[str] = None
    cuisine: Optional[str] = None
    caloriesPerServing: Optional[conint(ge=0)] = None
    tags: List[str] = []
    image: Optional[str] = None
    rating: Optional[confloat(ge=0, le=5)] = None
    reviewCount: Optional[conint(ge=0)] = None
    mealType: List[str] = []

class RecipeOut(RecipeBase):
    id: int
    class Config:
        from_attributes = True

class SearchResponse(BaseModel):
    total: int
    items: List[RecipeOut]