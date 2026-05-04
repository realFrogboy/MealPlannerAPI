from datetime import date, timedelta


BASE_PARAMS = {
    "days": 3,
    "target_calories": 2000,
    "max_prep_time": 60,
    "exclude_ingredients": [],
}


def test_generate_plan_success(client, auth_headers, seeded_recipes):
    resp = client.post("/meal-plans/generate", json=BASE_PARAMS, headers=auth_headers)
    assert resp.status_code == 201
    data = resp.json()
    assert data["status"] == "active"
    assert data["target_calories"] == 2000
    # 3 days × 3 meal slots × 1–2 recipes each
    assert len(data["items"]) >= 9


def test_generate_plan_correct_dates(client, auth_headers, seeded_recipes):
    start = date.today().isoformat()
    params = {**BASE_PARAMS, "start_date": start, "days": 5}
    resp = client.post("/meal-plans/generate", json=params, headers=auth_headers)
    assert resp.status_code == 201
    data = resp.json()
    assert data["start_date"] == start
    expected_end = (date.today() + timedelta(days=4)).isoformat()
    assert data["end_date"] == expected_end


def test_generate_plan_items_have_correct_meal_types(client, auth_headers, seeded_recipes):
    resp = client.post("/meal-plans/generate", json=BASE_PARAMS, headers=auth_headers)
    items = resp.json()["items"]
    meal_types = {item["meal_type"] for item in items}
    assert meal_types == {"breakfast", "lunch", "dinner"}


def test_generate_plan_no_excluded_ingredient(client, auth_headers, seeded_recipes):
    params = {**BASE_PARAMS, "exclude_ingredients": ["овёс"]}
    resp = client.post("/meal-plans/generate", json=params, headers=auth_headers)
    assert resp.status_code == 201
    items = resp.json()["items"]
    for item in items:
        ingredient_names = [ing["name"] for ing in item["recipe"]["ingredients"]]
        assert "овёс" not in ingredient_names


def test_generate_plan_activates_and_completes_previous(client, auth_headers, seeded_recipes):
    resp1 = client.post("/meal-plans/generate", json=BASE_PARAMS, headers=auth_headers)
    plan1_id = resp1.json()["id"]

    resp2 = client.post("/meal-plans/generate", json=BASE_PARAMS, headers=auth_headers)
    assert resp2.json()["status"] == "active"

    resp_plan1 = client.get(f"/meal-plans/{plan1_id}", headers=auth_headers)
    assert resp_plan1.json()["status"] == "completed"


def test_generate_plan_requires_days_gte_1(client, auth_headers, seeded_recipes):
    resp = client.post("/meal-plans/generate", json={**BASE_PARAMS, "days": 0}, headers=auth_headers)
    assert resp.status_code == 422


def test_list_plans(client, auth_headers, seeded_recipes):
    client.post("/meal-plans/generate", json=BASE_PARAMS, headers=auth_headers)
    client.post("/meal-plans/generate", json=BASE_PARAMS, headers=auth_headers)

    resp = client.get("/meal-plans/", headers=auth_headers)
    assert resp.status_code == 200
    assert len(resp.json()) == 2


def test_list_plans_isolation_between_users(client, seeded_recipes):
    client.post("/auth/register", json={"email": "alice@example.com", "password": "pass"})
    client.post("/auth/register", json={"email": "bob@example.com", "password": "pass"})

    def get_headers(email):
        resp = client.post("/auth/login", json={"email": email, "password": "pass"})
        return {"Authorization": f"Bearer {resp.json()['access_token']}"}

    alice = get_headers("alice@example.com")
    bob = get_headers("bob@example.com")

    client.post("/meal-plans/generate", json=BASE_PARAMS, headers=alice)

    resp = client.get("/meal-plans/", headers=bob)
    assert resp.json() == []


def test_get_plan(client, auth_headers, seeded_recipes):
    plan_id = client.post(
        "/meal-plans/generate", json=BASE_PARAMS, headers=auth_headers
    ).json()["id"]

    resp = client.get(f"/meal-plans/{plan_id}", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["id"] == plan_id


def test_get_plan_not_found(client, auth_headers):
    resp = client.get("/meal-plans/9999", headers=auth_headers)
    assert resp.status_code == 404


def test_get_nutrition_by_day(client, auth_headers, seeded_recipes):
    plan_id = client.post(
        "/meal-plans/generate", json=BASE_PARAMS, headers=auth_headers
    ).json()["id"]

    resp = client.get(f"/meal-plans/{plan_id}/nutrition", headers=auth_headers)
    assert resp.status_code == 200
    days = resp.json()
    assert len(days) == 3
    for day in days:
        assert day["total_calories"] > 0
        assert "total_protein" in day
        assert "total_fat" in day
        assert "total_carbs" in day


def test_nutrition_sorted_by_day(client, auth_headers, seeded_recipes):
    plan_id = client.post(
        "/meal-plans/generate", json={**BASE_PARAMS, "days": 5}, headers=auth_headers
    ).json()["id"]

    days = client.get(f"/meal-plans/{plan_id}/nutrition", headers=auth_headers).json()
    day_numbers = [d["day_number"] for d in days]
    assert day_numbers == sorted(day_numbers)


def test_delete_plan(client, auth_headers, seeded_recipes):
    plan_id = client.post(
        "/meal-plans/generate", json=BASE_PARAMS, headers=auth_headers
    ).json()["id"]

    resp = client.delete(f"/meal-plans/{plan_id}", headers=auth_headers)
    assert resp.status_code == 204

    resp = client.get(f"/meal-plans/{plan_id}", headers=auth_headers)
    assert resp.status_code == 404


def test_cannot_access_other_users_plan(client, seeded_recipes):
    client.post("/auth/register", json={"email": "alice@example.com", "password": "pass"})
    client.post("/auth/register", json={"email": "bob@example.com", "password": "pass"})

    def get_headers(email):
        resp = client.post("/auth/login", json={"email": email, "password": "pass"})
        return {"Authorization": f"Bearer {resp.json()['access_token']}"}

    alice = get_headers("alice@example.com")
    bob = get_headers("bob@example.com")

    plan_id = client.post(
        "/meal-plans/generate", json=BASE_PARAMS, headers=alice
    ).json()["id"]

    resp = client.get(f"/meal-plans/{plan_id}", headers=bob)
    assert resp.status_code == 404
