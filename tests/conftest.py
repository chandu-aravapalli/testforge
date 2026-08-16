import os
import time
import requests
import pytest

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture(scope="session", autouse=True)
def wait_for_api():
    for _ in range(30):
        try:
            if requests.get(f"{BASE_URL}/health", timeout=1).status_code == 200:
                return
        except requests.RequestException:
            time.sleep(1)
    raise RuntimeError("API did not become healthy")

@pytest.fixture
def registered_user():
    email = f"test_{int(time.time() * 1000000)}@example.com"
    payload = {"email": email, "password": "Password123!"}
    r = requests.post(f"{BASE_URL}/api/register", json=payload, timeout=5)
    assert r.status_code == 201
    return {"email": email, "password": payload["password"], "id": r.json()["id"]}
