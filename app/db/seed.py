"""Initial recipe data seeded into the database on first startup."""

from sqlalchemy.orm import Session

from app.models.recipe import Ingredient, Recipe

RECIPES: list[dict] = [
    # ------------------------------------------------------------------ breakfast
    {
        "name": "Oatmeal with berries",
        "meal_type": "breakfast",
        "calories": 350, "protein": 12.0, "fat": 6.0, "carbs": 60.0, "prep_time": 10,
        "ingredients": [
            {"name": "oats", "amount": 100, "unit": "g"},
            {"name": "blueberries", "amount": 50, "unit": "g"},
            {"name": "milk", "amount": 200, "unit": "ml"},
        ],
    },
    {
        "name": "Scrambled eggs",
        "meal_type": "breakfast",
        "calories": 300, "protein": 20.0, "fat": 18.0, "carbs": 5.0, "prep_time": 10,
        "ingredients": [
            {"name": "eggs", "amount": 3, "unit": "pcs"},
            {"name": "butter", "amount": 10, "unit": "g"},
        ],
    },
    {
        "name": "Greek yogurt with granola",
        "meal_type": "breakfast",
        "calories": 320, "protein": 15.0, "fat": 8.0, "carbs": 45.0, "prep_time": 5,
        "ingredients": [
            {"name": "greek yogurt", "amount": 200, "unit": "g"},
            {"name": "granola", "amount": 50, "unit": "g"},
            {"name": "honey", "amount": 10, "unit": "g"},
        ],
    },
    {
        "name": "Banana pancakes",
        "meal_type": "breakfast",
        "calories": 380, "protein": 10.0, "fat": 8.0, "carbs": 65.0, "prep_time": 20,
        "ingredients": [
            {"name": "banana", "amount": 1, "unit": "pcs"},
            {"name": "eggs", "amount": 2, "unit": "pcs"},
            {"name": "flour", "amount": 80, "unit": "g"},
            {"name": "milk", "amount": 100, "unit": "ml"},
        ],
    },
    {
        "name": "Avocado toast",
        "meal_type": "breakfast",
        "calories": 290, "protein": 8.0, "fat": 14.0, "carbs": 32.0, "prep_time": 10,
        "ingredients": [
            {"name": "bread", "amount": 2, "unit": "slices"},
            {"name": "avocado", "amount": 1, "unit": "pcs"},
            {"name": "lemon juice", "amount": 10, "unit": "ml"},
        ],
    },
    {
        "name": "Cottage cheese with fruit",
        "meal_type": "breakfast",
        "calories": 250, "protein": 20.0, "fat": 4.0, "carbs": 28.0, "prep_time": 5,
        "ingredients": [
            {"name": "cottage cheese", "amount": 200, "unit": "g"},
            {"name": "strawberries", "amount": 80, "unit": "g"},
            {"name": "honey", "amount": 10, "unit": "g"},
        ],
    },
    {
        "name": "Smoothie bowl",
        "meal_type": "breakfast",
        "calories": 340, "protein": 8.0, "fat": 5.0, "carbs": 65.0, "prep_time": 10,
        "ingredients": [
            {"name": "frozen banana", "amount": 150, "unit": "g"},
            {"name": "frozen mango", "amount": 100, "unit": "g"},
            {"name": "granola", "amount": 30, "unit": "g"},
            {"name": "coconut milk", "amount": 100, "unit": "ml"},
        ],
    },
    {
        "name": "Fried eggs with toast",
        "meal_type": "breakfast",
        "calories": 380, "protein": 18.0, "fat": 20.0, "carbs": 30.0, "prep_time": 10,
        "ingredients": [
            {"name": "eggs", "amount": 2, "unit": "pcs"},
            {"name": "bread", "amount": 2, "unit": "slices"},
            {"name": "butter", "amount": 10, "unit": "g"},
        ],
    },
    {
        "name": "Muesli with milk",
        "meal_type": "breakfast",
        "calories": 360, "protein": 12.0, "fat": 7.0, "carbs": 62.0, "prep_time": 5,
        "ingredients": [
            {"name": "muesli", "amount": 100, "unit": "g"},
            {"name": "milk", "amount": 250, "unit": "ml"},
        ],
    },
    {
        "name": "Vegetable omelette",
        "meal_type": "breakfast",
        "calories": 280, "protein": 24.0, "fat": 15.0, "carbs": 8.0, "prep_time": 15,
        "ingredients": [
            {"name": "eggs", "amount": 3, "unit": "pcs"},
            {"name": "bell pepper", "amount": 60, "unit": "g"},
            {"name": "spinach", "amount": 40, "unit": "g"},
            {"name": "olive oil", "amount": 10, "unit": "ml"},
        ],
    },
    # ------------------------------------------------------------------ lunch
    {
        "name": "Chicken soup",
        "meal_type": "lunch",
        "calories": 450, "protein": 35.0, "fat": 12.0, "carbs": 30.0, "prep_time": 40,
        "ingredients": [
            {"name": "chicken breast", "amount": 200, "unit": "g"},
            {"name": "carrots", "amount": 80, "unit": "g"},
            {"name": "potatoes", "amount": 100, "unit": "g"},
        ],
    },
    {
        "name": "Pasta with tomato sauce",
        "meal_type": "lunch",
        "calories": 520, "protein": 18.0, "fat": 10.0, "carbs": 85.0, "prep_time": 25,
        "ingredients": [
            {"name": "pasta", "amount": 150, "unit": "g"},
            {"name": "tomato sauce", "amount": 100, "unit": "g"},
            {"name": "parmesan", "amount": 20, "unit": "g"},
        ],
    },
    {
        "name": "Caesar salad with chicken",
        "meal_type": "lunch",
        "calories": 480, "protein": 32.0, "fat": 22.0, "carbs": 25.0, "prep_time": 15,
        "ingredients": [
            {"name": "chicken breast", "amount": 150, "unit": "g"},
            {"name": "romaine lettuce", "amount": 100, "unit": "g"},
            {"name": "caesar dressing", "amount": 40, "unit": "g"},
            {"name": "croutons", "amount": 30, "unit": "g"},
        ],
    },
    {
        "name": "Grilled chicken with rice",
        "meal_type": "lunch",
        "calories": 510, "protein": 42.0, "fat": 8.0, "carbs": 55.0, "prep_time": 30,
        "ingredients": [
            {"name": "chicken breast", "amount": 200, "unit": "g"},
            {"name": "rice", "amount": 120, "unit": "g"},
            {"name": "olive oil", "amount": 10, "unit": "ml"},
        ],
    },
    {
        "name": "Lentil soup",
        "meal_type": "lunch",
        "calories": 420, "protein": 22.0, "fat": 8.0, "carbs": 58.0, "prep_time": 35,
        "ingredients": [
            {"name": "red lentils", "amount": 150, "unit": "g"},
            {"name": "carrots", "amount": 80, "unit": "g"},
            {"name": "onion", "amount": 60, "unit": "g"},
            {"name": "olive oil", "amount": 15, "unit": "ml"},
        ],
    },
    {
        "name": "Tuna salad",
        "meal_type": "lunch",
        "calories": 350, "protein": 30.0, "fat": 14.0, "carbs": 18.0, "prep_time": 10,
        "ingredients": [
            {"name": "canned tuna", "amount": 160, "unit": "g"},
            {"name": "mixed greens", "amount": 100, "unit": "g"},
            {"name": "olive oil", "amount": 15, "unit": "ml"},
            {"name": "cherry tomatoes", "amount": 80, "unit": "g"},
        ],
    },
    {
        "name": "Turkey wrap",
        "meal_type": "lunch",
        "calories": 460, "protein": 30.0, "fat": 14.0, "carbs": 48.0, "prep_time": 15,
        "ingredients": [
            {"name": "tortilla", "amount": 1, "unit": "pcs"},
            {"name": "turkey breast", "amount": 150, "unit": "g"},
            {"name": "lettuce", "amount": 40, "unit": "g"},
            {"name": "tomato", "amount": 60, "unit": "g"},
        ],
    },
    {
        "name": "Vegetable stir fry with tofu",
        "meal_type": "lunch",
        "calories": 380, "protein": 18.0, "fat": 12.0, "carbs": 45.0, "prep_time": 20,
        "ingredients": [
            {"name": "tofu", "amount": 200, "unit": "g"},
            {"name": "broccoli", "amount": 100, "unit": "g"},
            {"name": "bell pepper", "amount": 80, "unit": "g"},
            {"name": "soy sauce", "amount": 20, "unit": "ml"},
        ],
    },
    {
        "name": "Pea soup",
        "meal_type": "lunch",
        "calories": 390, "protein": 20.0, "fat": 10.0, "carbs": 48.0, "prep_time": 40,
        "ingredients": [
            {"name": "green peas", "amount": 200, "unit": "g"},
            {"name": "potatoes", "amount": 100, "unit": "g"},
            {"name": "smoked sausage", "amount": 60, "unit": "g"},
        ],
    },
    {
        "name": "Buckwheat with mushrooms",
        "meal_type": "lunch",
        "calories": 430, "protein": 15.0, "fat": 10.0, "carbs": 65.0, "prep_time": 30,
        "ingredients": [
            {"name": "buckwheat", "amount": 150, "unit": "g"},
            {"name": "mushrooms", "amount": 150, "unit": "g"},
            {"name": "onion", "amount": 60, "unit": "g"},
            {"name": "butter", "amount": 15, "unit": "g"},
        ],
    },
    # ------------------------------------------------------------------ dinner
    {
        "name": "Salmon with vegetables",
        "meal_type": "dinner",
        "calories": 520, "protein": 40.0, "fat": 22.0, "carbs": 20.0, "prep_time": 30,
        "ingredients": [
            {"name": "salmon fillet", "amount": 200, "unit": "g"},
            {"name": "broccoli", "amount": 150, "unit": "g"},
            {"name": "olive oil", "amount": 15, "unit": "ml"},
        ],
    },
    {
        "name": "Beef stir fry with rice",
        "meal_type": "dinner",
        "calories": 610, "protein": 38.0, "fat": 18.0, "carbs": 65.0, "prep_time": 35,
        "ingredients": [
            {"name": "beef", "amount": 180, "unit": "g"},
            {"name": "rice", "amount": 150, "unit": "g"},
            {"name": "soy sauce", "amount": 20, "unit": "ml"},
        ],
    },
    {
        "name": "Baked chicken thighs",
        "meal_type": "dinner",
        "calories": 480, "protein": 38.0, "fat": 20.0, "carbs": 25.0, "prep_time": 45,
        "ingredients": [
            {"name": "chicken thighs", "amount": 250, "unit": "g"},
            {"name": "garlic", "amount": 10, "unit": "g"},
            {"name": "olive oil", "amount": 15, "unit": "ml"},
            {"name": "potatoes", "amount": 100, "unit": "g"},
        ],
    },
    {
        "name": "Shrimp pasta",
        "meal_type": "dinner",
        "calories": 540, "protein": 32.0, "fat": 14.0, "carbs": 68.0, "prep_time": 25,
        "ingredients": [
            {"name": "pasta", "amount": 150, "unit": "g"},
            {"name": "shrimp", "amount": 150, "unit": "g"},
            {"name": "garlic", "amount": 10, "unit": "g"},
            {"name": "olive oil", "amount": 20, "unit": "ml"},
        ],
    },
    {
        "name": "Chicken curry with rice",
        "meal_type": "dinner",
        "calories": 580, "protein": 36.0, "fat": 16.0, "carbs": 62.0, "prep_time": 40,
        "ingredients": [
            {"name": "chicken breast", "amount": 200, "unit": "g"},
            {"name": "rice", "amount": 130, "unit": "g"},
            {"name": "coconut milk", "amount": 100, "unit": "ml"},
            {"name": "curry paste", "amount": 30, "unit": "g"},
        ],
    },
    {
        "name": "Grilled salmon with asparagus",
        "meal_type": "dinner",
        "calories": 450, "protein": 42.0, "fat": 20.0, "carbs": 12.0, "prep_time": 25,
        "ingredients": [
            {"name": "salmon fillet", "amount": 220, "unit": "g"},
            {"name": "asparagus", "amount": 150, "unit": "g"},
            {"name": "lemon", "amount": 1, "unit": "pcs"},
            {"name": "olive oil", "amount": 10, "unit": "ml"},
        ],
    },
    {
        "name": "Pork tenderloin with potatoes",
        "meal_type": "dinner",
        "calories": 560, "protein": 38.0, "fat": 18.0, "carbs": 48.0, "prep_time": 50,
        "ingredients": [
            {"name": "pork tenderloin", "amount": 200, "unit": "g"},
            {"name": "potatoes", "amount": 200, "unit": "g"},
            {"name": "rosemary", "amount": 5, "unit": "g"},
            {"name": "olive oil", "amount": 15, "unit": "ml"},
        ],
    },
    {
        "name": "Vegetable lasagna",
        "meal_type": "dinner",
        "calories": 490, "protein": 20.0, "fat": 18.0, "carbs": 58.0, "prep_time": 60,
        "ingredients": [
            {"name": "lasagna sheets", "amount": 120, "unit": "g"},
            {"name": "zucchini", "amount": 100, "unit": "g"},
            {"name": "tomato sauce", "amount": 150, "unit": "g"},
            {"name": "mozzarella", "amount": 80, "unit": "g"},
        ],
    },
    {
        "name": "Cod with roasted vegetables",
        "meal_type": "dinner",
        "calories": 400, "protein": 36.0, "fat": 12.0, "carbs": 28.0, "prep_time": 35,
        "ingredients": [
            {"name": "cod fillet", "amount": 220, "unit": "g"},
            {"name": "zucchini", "amount": 100, "unit": "g"},
            {"name": "cherry tomatoes", "amount": 80, "unit": "g"},
            {"name": "olive oil", "amount": 15, "unit": "ml"},
        ],
    },
    {
        "name": "Beef meatballs with spaghetti",
        "meal_type": "dinner",
        "calories": 620, "protein": 35.0, "fat": 22.0, "carbs": 70.0, "prep_time": 40,
        "ingredients": [
            {"name": "ground beef", "amount": 180, "unit": "g"},
            {"name": "spaghetti", "amount": 150, "unit": "g"},
            {"name": "tomato sauce", "amount": 120, "unit": "g"},
            {"name": "parmesan", "amount": 20, "unit": "g"},
        ],
    },
]


def seed_recipes(db: Session) -> None:
    """Populate the recipes table with default data if it is empty."""
    if db.query(Recipe).first():
        return

    for data in RECIPES:
        ingredients_data = data.pop("ingredients")
        recipe = Recipe(**data)
        db.add(recipe)
        db.flush()
        for ing in ingredients_data:
            db.add(Ingredient(recipe_id=recipe.id, **ing))
        data["ingredients"] = ingredients_data  # restore for idempotency

    db.commit()
