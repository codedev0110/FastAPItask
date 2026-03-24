def test_register_success(client) -> None:
    payload = {
        "username": "john_doe",
        "email": "john@example.com",
        "password": "strongpassword123",
    }
    response = client.post("/api/auth/register", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["username"] == payload["username"]
    assert body["email"] == payload["email"]
    assert "id" in body


def test_login_success(client) -> None:
    register_payload = {
        "username": "jane_doe",
        "email": "jane@example.com",
        "password": "strongpassword123",
    }
    client.post("/api/auth/register", json=register_payload)

    login_payload = {"email": "jane@example.com", "password": "strongpassword123"}
    response = client.post("/api/auth/login", json=login_payload)
    assert response.status_code == 200
    body = response.json()
    assert "access_token" in body
    assert body["token_type"] == "bearer"
