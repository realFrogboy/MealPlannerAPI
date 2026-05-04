import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.db.database import Base, get_db
from app.main import app

TEST_DATABASE_URL = "sqlite:///./test.db"

test_engine = create_engine(
    TEST_DATABASE_URL, connect_args={"check_same_thread": False}
)


def override_get_db():
    with Session(test_engine) as session:
        yield session


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def reset_db():
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def registered_user(client):
    client.post("/auth/register", json={"email": "test@example.com", "password": "secret123"})
    return {"email": "test@example.com", "password": "secret123"}


@pytest.fixture
def auth_headers(client, registered_user):
    resp = client.post("/auth/login", json=registered_user)
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


RECIPE_BREAKFAST = {
    "name": "Овсянка",
    "meal_type": "breakfast",
    "calories": 350,
    "protein": 12.0,
    "fat": 6.0,
    "carbs": 60.0,
    "prep_time": 10,
    "ingredients": [{"name": "овёс", "amount": 100, "unit": "г"}],
}

RECIPE_LUNCH = {
    "name": "Куриный суп",
    "meal_type": "lunch",
    "calories": 450,
    "protein": 30.0,
    "fat": 10.0,
    "carbs": 40.0,
    "prep_time": 30,
    "ingredients": [{"name": "курица", "amount": 200, "unit": "г"}],
}

RECIPE_DINNER = {
    "name": "Гречка с котлетой",
    "meal_type": "dinner",
    "calories": 600,
    "protein": 35.0,
    "fat": 20.0,
    "carbs": 70.0,
    "prep_time": 40,
    "ingredients": [{"name": "гречка", "amount": 150, "unit": "г"}],
}


@pytest.fixture
def seeded_recipes(client, auth_headers):
    ids = []
    for recipe in [RECIPE_BREAKFAST, RECIPE_LUNCH, RECIPE_DINNER]:
        resp = client.post("/recipes/", json=recipe, headers=auth_headers)
        assert resp.status_code == 201
        ids.append(resp.json()["id"])
    return ids
