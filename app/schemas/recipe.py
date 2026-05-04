"""Pydantic schemas for recipe and ingredient requests and responses."""

from typing import Literal

from pydantic import BaseModel, Field

MealType = Literal["breakfast", "lunch", "dinner"]


class IngredientCreate(BaseModel):
    """Payload for creating an ingredient."""

    name: str
    amount: float = Field(gt=0)
    unit: str


class IngredientOut(IngredientCreate):
    """Ingredient data returned by the API."""

    id: int

    model_config = {"from_attributes": True}


class RecipeCreate(BaseModel):
    """Payload for creating a recipe."""

    name: str
    description: str | None = None
    meal_type: MealType
    calories: int = Field(gt=0)
    protein: float = Field(ge=0)
    fat: float = Field(ge=0)
    carbs: float = Field(ge=0)
    prep_time: int = Field(gt=0, description="Preparation time in minutes")
    ingredients: list[IngredientCreate] = []


class RecipeOut(BaseModel):
    """Recipe data returned by the API."""

    id: int
    name: str
    description: str | None
    meal_type: str
    calories: int
    protein: float
    fat: float
    carbs: float
    prep_time: int
    ingredients: list[IngredientOut]

    model_config = {"from_attributes": True}


class RecipeUpdate(BaseModel):
    """Payload for partially updating a recipe."""

    name: str | None = None
    description: str | None = None
    meal_type: MealType | None = None
    calories: int | None = Field(default=None, gt=0)
    protein: float | None = Field(default=None, ge=0)
    fat: float | None = Field(default=None, ge=0)
    carbs: float | None = Field(default=None, ge=0)
    prep_time: int | None = Field(default=None, gt=0)
