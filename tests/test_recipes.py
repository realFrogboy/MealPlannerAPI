from tests.conftest import RECIPE_BREAKFAST, RECIPE_LUNCH


def test_create_recipe(client, auth_headers):
    resp = client.post("/recipes/", json=RECIPE_BREAKFAST, headers=auth_headers)
    assert resp.status_code == 201
    data = resp.json()
    assert data["name"] == "Овсянка"
    assert data["meal_type"] == "breakfast"
    assert data["ingredients"][0]["name"] == "овёс"


def test_create_recipe_invalid_meal_type(client, auth_headers):
    bad = {**RECIPE_BREAKFAST, "meal_type": "snack"}
    resp = client.post("/recipes/", json=bad, headers=auth_headers)
    assert resp.status_code == 422


def test_create_recipe_negative_calories(client, auth_headers):
    bad = {**RECIPE_BREAKFAST, "calories": -100}
    resp = client.post("/recipes/", json=bad, headers=auth_headers)
    assert resp.status_code == 422


def test_list_recipes(client, auth_headers, seeded_recipes):
    resp = client.get("/recipes/", headers=auth_headers)
    assert resp.status_code == 200
    assert len(resp.json()) == 3


def test_list_recipes_filter_by_meal_type(client, auth_headers, seeded_recipes):
    resp = client.get("/recipes/?meal_type=breakfast", headers=auth_headers)
    assert resp.status_code == 200
    results = resp.json()
    assert len(results) == 1
    assert results[0]["meal_type"] == "breakfast"


def test_list_recipes_filter_by_prep_time(client, auth_headers, seeded_recipes):
    resp = client.get("/recipes/?max_prep_time=15", headers=auth_headers)
    assert resp.status_code == 200
    assert all(r["prep_time"] <= 15 for r in resp.json())


def test_get_recipe(client, auth_headers, seeded_recipes):
    recipe_id = seeded_recipes[0]
    resp = client.get(f"/recipes/{recipe_id}", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["id"] == recipe_id


def test_get_recipe_not_found(client, auth_headers):
    resp = client.get("/recipes/9999", headers=auth_headers)
    assert resp.status_code == 404


def test_update_recipe(client, auth_headers, seeded_recipes):
    recipe_id = seeded_recipes[0]
    resp = client.patch(
        f"/recipes/{recipe_id}",
        json={"calories": 400, "name": "Овсянка с бананом"},
        headers=auth_headers,
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["calories"] == 400
    assert data["name"] == "Овсянка с бананом"


def test_update_recipe_not_found(client, auth_headers):
    resp = client.patch("/recipes/9999", json={"calories": 400}, headers=auth_headers)
    assert resp.status_code == 404


def test_delete_recipe(client, auth_headers, seeded_recipes):
    recipe_id = seeded_recipes[0]
    resp = client.delete(f"/recipes/{recipe_id}", headers=auth_headers)
    assert resp.status_code == 204

    resp = client.get(f"/recipes/{recipe_id}", headers=auth_headers)
    assert resp.status_code == 404


def test_create_recipe_requires_auth(client):
    resp = client.post("/recipes/", json=RECIPE_LUNCH)
    assert resp.status_code == 401
