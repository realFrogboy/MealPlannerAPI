"""SQLAlchemy models for recipes and ingredients tables."""

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Recipe(Base):  # pylint: disable=too-few-public-methods
    """A recipe with nutritional info and a list of ingredients."""

    __tablename__ = "recipes"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    description: Mapped[str | None] = mapped_column(Text)
    meal_type: Mapped[str] = mapped_column(String(20))  # breakfast | lunch | dinner
    calories: Mapped[int]
    protein: Mapped[float]
    fat: Mapped[float]
    carbs: Mapped[float]
    prep_time: Mapped[int]  # minutes

    ingredients: Mapped[list["Ingredient"]] = relationship(
        back_populates="recipe", cascade="all, delete-orphan"
    )
    meal_plan_items: Mapped[list["MealPlanItem"]] = relationship(  # noqa: F821
        back_populates="recipe"
    )


class Ingredient(Base):  # pylint: disable=too-few-public-methods
    """A single ingredient belonging to a recipe."""

    __tablename__ = "ingredients"

    id: Mapped[int] = mapped_column(primary_key=True)
    recipe_id: Mapped[int] = mapped_column(ForeignKey("recipes.id"))
    name: Mapped[str] = mapped_column(String(255))
    amount: Mapped[float]
    unit: Mapped[str] = mapped_column(String(50))

    recipe: Mapped["Recipe"] = relationship(back_populates="ingredients")
