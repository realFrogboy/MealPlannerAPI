"""Meal Planner API application entry point."""

from fastapi import FastAPI
from sqlalchemy.orm import Session

from app.db.database import Base, engine
from app.db.seed import seed_recipes
from app.routers import auth, meal_plans, recipes

Base.metadata.create_all(bind=engine)

with Session(engine) as db:
    seed_recipes(db)

app = FastAPI(title="Meal Planner API", version="0.1.0")

app.include_router(auth.router)
app.include_router(recipes.router)
app.include_router(meal_plans.router)
