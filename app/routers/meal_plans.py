"""Endpoints for generating and managing meal plans."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.db.database import get_db
from app.models.meal_plan import MealPlan
from app.models.user import User
from app.schemas.meal_plan import (
    DayNutrition,
    MealPlanGenerate,
    MealPlanOut,
    MealPlanSummary,
)
from app.services.meal_plan_generator import generate_meal_plan, get_nutrition_by_day

router = APIRouter(prefix="/meal-plans", tags=["meal-plans"])


def _get_own_plan(plan_id: int, user: User, db: Session) -> MealPlan:
    """Return a meal plan that belongs to the given user, or raise 404."""
    plan = db.get(MealPlan, plan_id)
    if not plan or plan.user_id != user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meal plan not found")
    return plan


@router.post("/generate", response_model=MealPlanOut, status_code=status.HTTP_201_CREATED)
def generate(
    body: MealPlanGenerate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Generate a new meal plan for the current user."""
    return generate_meal_plan(db, body, current_user.id)


@router.get("/", response_model=list[MealPlanSummary])
def list_plans(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Return all meal plans for the current user, newest first."""
    return (
        db.query(MealPlan)
        .filter(MealPlan.user_id == current_user.id)
        .order_by(MealPlan.created_at.desc())
        .all()
    )


@router.get("/{plan_id}", response_model=MealPlanOut)
def get_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Return a meal plan with all its items."""
    return _get_own_plan(plan_id, current_user, db)


@router.get("/{plan_id}/nutrition", response_model=list[DayNutrition])
def get_plan_nutrition(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Return aggregated nutrition values for each day of the plan."""
    plan = _get_own_plan(plan_id, current_user, db)
    return get_nutrition_by_day(plan)


@router.delete("/{plan_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Delete a meal plan and all its items."""
    plan = _get_own_plan(plan_id, current_user, db)
    db.delete(plan)
    db.commit()
