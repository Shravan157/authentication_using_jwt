from app.tests.conftest import client

def test_register_returns_created_user(client):
    response = client.post("/auth/register",json={
        "username":"alice","password":"correct-horse-123"
    })

    assert response.status_code == 201
    assert response.json()['username'] == "alice"
    assert "hashed_password" not in response.json()

def test_register_rejects_duplicate_username(client):
    payload = {'username':'alice','password':'correct-horse-123'}

    first = client.post("/auth/register",json=payload)
    second = client.post('/auth/register',json=payload)
    assert first.status_code == 201
    assert second.status_code == 409
    assert second.json()["detail"] == "User with the same username already exists"


def test_login_returns_access_token(client):
    client.post(
        "/auth/register",
        json={"username": "alice", "password": "correct-horse-123"},
    )

    response = client.post(
        "/auth/login",
        data={"username": "alice", "password": "correct-horse-123"},
    )

    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]

def test_current_user_returns_logged_in_user(client):
    client.post(
        "/auth/register",
        json={"username": "alice", "password": "correct-horse-123"},
    )

    login_response = client.post(
        "/auth/login",
        data={"username": "alice", "password": "correct-horse-123"},
    )
    token = login_response.json()["access_token"]

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["username"] == "alice"
    assert "hashed_password" not in response.json()

def test_current_user_requires_token(client):
    response = client.get("/users/me")

    assert response.status_code == 401

def test_login_rejects_wrong_password(client):
    client.post(
        "/auth/register",
        json={"username": "alice", "password": "correct-horse-123"},
    )

    response = client.post(
        "/auth/login",
        data={"username": "alice", "password": "wrong-password"},
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "incorrect username or password"

def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "200 Ok"}