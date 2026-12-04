USER = {"email": "ivan@mail.com", "name": "Ivan"}


def test_create_and_get_user(client):
    created = client.post("/users", json=USER)
    assert created.status_code == 201

    fetched = client.get(f"/users/{created.json()['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["email"] == USER["email"]


def test_duplicate_returns_409(client):
    client.post("/users", json=USER)
    assert client.post("/users", json=USER).status_code == 409


def test_missing_returns_404(client):
    assert client.get("/users/999").status_code == 404


def test_invalid_email_returns_422(client):
    response = client.post("/users", json={"email": "bad", "name": "Ivan"})
    assert response.status_code == 422
