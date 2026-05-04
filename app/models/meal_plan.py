"""SQLAlchemy models for meal_plans and meal_plan_items tables."""

from datetime import date, datetime, timezone

from sqlalchemy import Date, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class MealPlan(Base):  # pylint: disable=too-few-public-methods
    """A user's meal plan covering a date range."""

    __tablename__ = "meal_plans"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    start_date: Mapped[date] = mapped_column(Date)
    end_date: Mapped[date] = mapped_column(Date)
    target_calories: Mapped[int]
    max_prep_time: Mapped[int]  # minutes
    status: Mapped[str] = mapped_column(String(20), default="draft")  # draft | active | completed
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    user: Mapped["User"] = relationship(back_populates="meal_plans")  # noqa: F821
    items: Mapped[list["MealPlanItem"]] = relationship(
        back_populates="meal_plan", cascade="all, delete-orphan"
    )


class MealPlanItem(Base):  # pylint: disable=too-few-public-methods
    """A single recipe assigned to a specific day and meal type within a plan."""

    __tablename__ = "meal_plan_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    meal_plan_id: Mapped[int] = mapped_column(ForeignKey("meal_plans.id"))
    recipe_id: Mapped[int] = mapped_column(ForeignKey("recipes.id"))
    day_number: Mapped[int]
    date: Mapped[date] = mapped_column(Date)
    meal_type: Mapped[str] = mapped_column(String(20))  # breakfast | lunch | dinner

    meal_plan: Mapped["MealPlan"] = relationship(back_populates="items")
    recipe: Mapped["Recipe"] = relationship(back_populates="meal_plan_items")  # noqa: F821
