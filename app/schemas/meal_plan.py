"""Pydantic schemas for meal plan generation, responses, and nutrition data."""

from datetime import date, datetime

from pydantic import BaseModel, Field

from app.schemas.recipe import RecipeOut


class MealPlanGenerate(BaseModel):
    """Parameters for generating a new meal plan."""

    start_date: date = Field(default_factory=date.today)
    days: int = Field(default=7, ge=1, le=30)
    target_calories: int = Field(default=2000, gt=0)
    max_prep_time: int = Field(default=60, gt=0, description="Max prep time in minutes")
    exclude_ingredients: list[str] = []


class MealPlanItemOut(BaseModel):
    """A single recipe slot within a meal plan."""

    id: int
    day_number: int
    date: date
    meal_type: str
    recipe: RecipeOut

    model_config = {"from_attributes": True}


class MealPlanOut(BaseModel):
    """Full meal plan with all items."""

    id: int
    start_date: date
    end_date: date
    target_calories: int
    max_prep_time: int
    status: str
    created_at: datetime
    items: list[MealPlanItemOut]

    model_config = {"from_attributes": True}


class MealPlanSummary(BaseModel):
    """Brief meal plan info without items, used in list responses."""

    id: int
    start_date: date
    end_date: date
    target_calories: int
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}


class DayNutrition(BaseModel):
    """Aggregated nutritional values for a single day of a meal plan."""

    day_number: int
    date: date
    total_calories: int
    total_protein: float
    total_fat: float
    total_carbs: float
