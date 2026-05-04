def test_register_success(client):
    resp = client.post("/auth/register", json={"email": "new@example.com", "password": "pass123"})
    assert resp.status_code == 201
    data = resp.json()
    assert data["email"] == "new@example.com"
    assert "id" in data
    assert "hashed_password" not in data


def test_register_duplicate_email(client, registered_user):
    resp = client.post("/auth/register", json=registered_user)
    assert resp.status_code == 409


def test_login_success(client, registered_user):
    resp = client.post("/auth/login", json=registered_user)
    assert resp.status_code == 200
    data = resp.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client, registered_user):
    resp = client.post("/auth/login", json={**registered_user, "password": "wrong"})
    assert resp.status_code == 401


def test_login_unknown_email(client):
    resp = client.post("/auth/login", json={"email": "nobody@example.com", "password": "x"})
    assert resp.status_code == 401


def test_protected_endpoint_without_token(client):
    resp = client.get("/recipes/")
    assert resp.status_code == 401


def test_protected_endpoint_with_invalid_token(client):
    resp = client.get("/recipes/", headers={"Authorization": "Bearer invalidtoken"})
    assert resp.status_code == 401
