import pytest
import requests

@pytest.mark.api
@pytest.mark.smoke
def test_health(base_url):
    r = requests.get(f"{base_url}/health", timeout=5)
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"

@pytest.mark.api
@pytest.mark.regression
def test_register_user(base_url):
    payload = {"email": "newuser@example.com", "password": "Password123!"}
    r = requests.post(f"{base_url}/api/register", json=payload, timeout=5)
    assert r.status_code in (201, 409)

@pytest.mark.api
@pytest.mark.regression
def test_reject_short_password(base_url):
    r = requests.post(
        f"{base_url}/api/register",
        json={"email": "short@example.com", "password": "123"},
        timeout=5
    )
    assert r.status_code == 400

@pytest.mark.api
@pytest.mark.smoke
def test_login_success(base_url, registered_user):
    r = requests.post(
        f"{base_url}/api/login",
        json={
            "email": registered_user["email"],
            "password": registered_user["password"]
        },
        timeout=5
    )
    assert r.status_code == 200
    assert "token" in r.json()

@pytest.mark.api
@pytest.mark.regression
def test_login_invalid_password(base_url, registered_user):
    r = requests.post(
        f"{base_url}/api/login",
        json={"email": registered_user["email"], "password": "WrongPassword"},
        timeout=5
    )
    assert r.status_code == 401
