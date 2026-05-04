# Meal Planner API

Author: Daniil Avdeev M01-508

A REST service for meal planning built with FastAPI. Users can manage recipes and automatically generate personalized meal plans for any period.

## Concepts

### Recipe
The core entity of the system. Each recipe belongs to one of three meal types: `breakfast`, `lunch`, or `dinner`. A recipe contains nutritional information (calories, protein, fat, carbs), preparation time, and a list of ingredients.

Recipes form a shared library — any registered user can add, edit, and delete them.

### Ingredient
A nested entity of a recipe. Each ingredient has a name, amount, and unit (g, ml, pcs, etc.). Ingredients are defined when creating a recipe and are used by the generation algorithm to exclude unwanted items from a meal plan.

### Meal Plan
A personal meal plan covering a specified number of days. Generated automatically based on user parameters: target daily calories, maximum preparation time, and a list of excluded ingredients.

Each plan contains items (`meal_plan_items`) — specific recipes assigned to each day and meal slot. When a new plan is generated, the previously active plan is automatically moved to `completed` status.

**Plan statuses:**
- `active` — the current plan (only one per user at a time)
- `completed` — a finished or replaced plan

### Generation Algorithm
A greedy algorithm assigns recipes to day/meal slots:
- For each slot (day × meal type) it picks the recipe whose calorie count is closest to the target for that slot
- Target calorie distribution: breakfast 25%, lunch 40%, dinner 35% of the daily goal
- The same recipe is not repeated in the same meal type more than once every 3 days
- Recipes containing any excluded ingredient are filtered out entirely

---

## Stack

- **FastAPI** — web framework
- **SQLAlchemy 2.0** — ORM
- **SQLite** — database (file is created automatically on first run)
- **JWT** (python-jose) — authentication
- **bcrypt** — password hashing
- **pytest + httpx** — testing

---

## Setup and Running

### Requirements
- Python 3.12+
- [uv](https://docs.astral.sh/uv/) — package manager

### Install dependencies

```bash
uv sync
```

### Environment configuration

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./meal_planner.db
```

### Start the server

```bash
uv run uvicorn app.main:app --reload
```

The server will be available at `http://localhost:8000`.

Interactive API documentation (Swagger UI) is available at `http://localhost:8000/docs`.

### Run tests

```bash
uv run pytest tests/ -v
```

---

## API

All endpoints except `/auth/register` and `/auth/login` require a JWT token in the request header:

```
Authorization: Bearer <token>
```

### Authentication

| Method | Path | Description |
|---|---|---|
| `POST` | `/auth/register` | Register a new user |
| `POST` | `/auth/login` | Log in and receive a JWT token |

**Register:**
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "mypassword"}'
```

**Login:**
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "mypassword"}'
# → {"access_token": "eyJ...", "token_type": "bearer"}
```

---

### Recipes

| Method | Path | Description |
|---|---|---|
| `POST` | `/recipes/` | Create a recipe |
| `GET` | `/recipes/` | List all recipes |
| `GET` | `/recipes/{id}` | Get a recipe by ID |
| `PATCH` | `/recipes/{id}` | Update recipe fields |
| `DELETE` | `/recipes/{id}` | Delete a recipe |

Optional query filters when listing: `?meal_type=breakfast`, `?max_prep_time=30`.

**Create a recipe:**
```bash
curl -X POST http://localhost:8000/recipes/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Oatmeal with berries",
    "meal_type": "breakfast",
    "calories": 350,
    "protein": 12.0,
    "fat": 6.0,
    "carbs": 60.0,
    "prep_time": 10,
    "ingredients": [
      {"name": "oats", "amount": 100, "unit": "g"},
      {"name": "blueberries", "amount": 50, "unit": "g"}
    ]
  }'
```

Valid `meal_type` values: `breakfast`, `lunch`, `dinner`.

---

### Meal Plans

| Method | Path | Description |
|---|---|---|
| `POST` | `/meal-plans/generate` | Generate a meal plan |
| `GET` | `/meal-plans/` | List all plans for the current user |
| `GET` | `/meal-plans/{id}` | Get a plan with all its items |
| `GET` | `/meal-plans/{id}/nutrition` | Get per-day nutrition breakdown |
| `DELETE` | `/meal-plans/{id}` | Delete a plan |

**Generate a plan:**
```bash
curl -X POST http://localhost:8000/meal-plans/generate \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "start_date": "2026-05-05",
    "days": 7,
    "target_calories": 2000,
    "max_prep_time": 30,
    "exclude_ingredients": ["gluten", "milk"]
  }'
```

**Generation parameters:**

| Parameter | Type | Default | Description |
|---|---|---|---|
| `start_date` | date | today | Start date of the plan |
| `days` | int | 7 | Number of days (1–30) |
| `target_calories` | int | 2000 | Target daily calorie intake |
| `max_prep_time` | int | 60 | Maximum preparation time in minutes |
| `exclude_ingredients` | list | [] | Ingredients to exclude from the plan |

**Get per-day nutrition:**
```bash
curl http://localhost:8000/meal-plans/1/nutrition \
  -H "Authorization: Bearer <token>"
# → [{"day_number": 1, "date": "2026-05-05", "total_calories": 1980, ...}, ...]
```
