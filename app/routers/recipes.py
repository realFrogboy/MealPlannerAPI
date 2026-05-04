"""CRUD endpoints for recipes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.db.database import get_db
from app.models.recipe import Ingredient, Recipe
from app.models.user import User
from app.schemas.recipe import RecipeCreate, RecipeOut, RecipeUpdate

router = APIRouter(prefix="/recipes", tags=["recipes"])


@router.post("/", response_model=RecipeOut, status_code=status.HTTP_201_CREATED)
def create_recipe(
    body: RecipeCreate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """Create a new recipe with its ingredients."""
    recipe = Recipe(
        name=body.name,
        description=body.description,
        meal_type=body.meal_type,
        calories=body.calories,
        protein=body.protein,
        fat=body.fat,
        carbs=body.carbs,
        prep_time=body.prep_time,
    )
    db.add(recipe)
    db.flush()

    for ing in body.ingredients:
        db.add(Ingredient(recipe_id=recipe.id, **ing.model_dump()))

    db.commit()
    db.refresh(recipe)
    return recipe


@router.get("/", response_model=list[RecipeOut])
def list_recipes(
    meal_type: str | None = None,
    max_prep_time: int | None = None,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """Return all recipes, with optional filters by meal type and prep time."""
    query = db.query(Recipe)
    if meal_type:
        query = query.filter(Recipe.meal_type == meal_type)
    if max_prep_time:
        query = query.filter(Recipe.prep_time <= max_prep_time)
    return query.all()


@router.get("/{recipe_id}", response_model=RecipeOut)
def get_recipe(
    recipe_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """Return a single recipe by ID."""
    recipe = db.get(Recipe, recipe_id)
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")
    return recipe


@router.patch("/{recipe_id}", response_model=RecipeOut)
def update_recipe(
    recipe_id: int,
    body: RecipeUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """Partially update a recipe's fields."""
    recipe = db.get(Recipe, recipe_id)
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")
    for field, value in body.model_dump(exclude_none=True).items():
        setattr(recipe, field, value)
    db.commit()
    db.refresh(recipe)
    return recipe


@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_recipe(
    recipe_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    """Delete a recipe and its ingredients."""
    recipe = db.get(Recipe, recipe_id)
    if not recipe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipe not found")
    db.delete(recipe)
    db.commit()
