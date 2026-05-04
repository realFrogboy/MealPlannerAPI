"""Meal plan generation algorithm and nutrition aggregation utilities."""

import random
from datetime import timedelta

from sqlalchemy.orm import Session

from app.models.meal_plan import MealPlan, MealPlanItem
from app.models.recipe import Recipe
from app.schemas.meal_plan import MealPlanGenerate

MEAL_TYPES = ["breakfast", "lunch", "dinner"]
# Target calorie share per meal type
MEAL_CALORIE_SHARE = {"breakfast": 0.25, "lunch": 0.40, "dinner": 0.35}
# How many last days to check for recipe repetition
NO_REPEAT_WINDOW = 3
# Maximum recipes allowed in one meal slot (e.g. main + side)
MAX_RECIPES_PER_SLOT = 2
# Only add another recipe to a slot if the remaining calorie deficit exceeds this
MIN_REMAINING_CAL = 200


def _get_candidate_recipes(
    db: Session,
    meal_type: str,
    max_prep_time: int,
    exclude_ingredients: list[str],
) -> list[Recipe]:
    """Return recipes matching the meal type, prep time, and ingredient exclusions."""
    recipes = (
        db.query(Recipe)
        .filter(Recipe.meal_type == meal_type, Recipe.prep_time <= max_prep_time)
        .all()
    )
    if not exclude_ingredients:
        return recipes

    exclude_lower = [name.lower() for name in exclude_ingredients]
    return [
        r for r in recipes
        if not any(ing.name.lower() in exclude_lower for ing in r.ingredients)
    ]


def _fill_meal_slot(
    candidates: list[Recipe],
    recently_used: set[int],
    target_calories: int,
) -> list[Recipe]:
    """Greedily fill a meal slot with up to MAX_RECIPES_PER_SLOT recipes.

    Adds a second recipe only when the calorie deficit after the first
    still exceeds MIN_REMAINING_CAL.
    """
    selected: list[Recipe] = []
    used_in_slot: set[int] = set()
    remaining = target_calories

    for _ in range(MAX_RECIPES_PER_SLOT):
        if remaining < MIN_REMAINING_CAL:
            break

        available = [
            r for r in candidates
            if r.id not in recently_used and r.id not in used_in_slot
        ]
        if not available:
            # Relax the no-repeat constraint if nothing else is left
            available = [r for r in candidates if r.id not in used_in_slot]
        if not available:
            break

        available.sort(key=lambda r, rem=remaining: abs(r.calories - rem))
        recipe = random.choice(available[:3])
        selected.append(recipe)
        used_in_slot.add(recipe.id)
        remaining -= recipe.calories

    return selected


def generate_meal_plan(
    db: Session,
    params: MealPlanGenerate,
    user_id: int,
) -> MealPlan:
    """Generate and persist a full meal plan for the given user."""
    db.query(MealPlan).filter(
        MealPlan.user_id == user_id,
        MealPlan.status == "active",
    ).update({"status": "completed"})

    end_date = params.start_date + timedelta(days=params.days - 1)
    plan = MealPlan(
        user_id=user_id,
        start_date=params.start_date,
        end_date=end_date,
        target_calories=params.target_calories,
        max_prep_time=params.max_prep_time,
        status="active",
    )
    db.add(plan)
    db.flush()

    # track used recipe ids per meal_type over the last NO_REPEAT_WINDOW days
    recent: dict[str, list[int]] = {mt: [] for mt in MEAL_TYPES}

    for day in range(1, params.days + 1):
        current_date = params.start_date + timedelta(days=day - 1)

        for meal_type in MEAL_TYPES:
            target_for_meal = int(
                params.target_calories * MEAL_CALORIE_SHARE[meal_type]
            )
            candidates = _get_candidate_recipes(
                db, meal_type, params.max_prep_time, params.exclude_ingredients
            )
            recently_used = set(recent[meal_type][-(NO_REPEAT_WINDOW - 1):])
            selected = _fill_meal_slot(candidates, recently_used, target_for_meal)

            for recipe in selected:
                recent[meal_type].append(recipe.id)
                db.add(MealPlanItem(
                    meal_plan_id=plan.id,
                    recipe_id=recipe.id,
                    day_number=day,
                    date=current_date,
                    meal_type=meal_type,
                ))

    db.commit()
    db.refresh(plan)
    return plan


def get_nutrition_by_day(plan: MealPlan) -> list[dict]:
    """Aggregate calories and macros per day for the given meal plan."""
    days: dict[int, dict] = {}
    for item in plan.items:
        if item.day_number not in days:
            days[item.day_number] = {
                "day_number": item.day_number,
                "date": item.date,
                "total_calories": 0,
                "total_protein": 0.0,
                "total_fat": 0.0,
                "total_carbs": 0.0,
            }
        d = days[item.day_number]
        d["total_calories"] += item.recipe.calories
        d["total_protein"] += item.recipe.protein
        d["total_fat"] += item.recipe.fat
        d["total_carbs"] += item.recipe.carbs

    return [days[k] for k in sorted(days)]
