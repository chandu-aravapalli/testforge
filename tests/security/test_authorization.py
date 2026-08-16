import pytest
import requests

@pytest.mark.security
@pytest.mark.regression
def test_profile_requires_authentication(base_url, registered_user):
    r = requests.get(
        f"{base_url}/api/users/{registered_user['id']}",
        timeout=5
    )
    assert r.status_code == 401

@pytest.mark.security
@pytest.mark.regression
def test_user_cannot_access_other_user_profile(base_url, registered_user):
    second = requests.post(
        f"{base_url}/api/register",
        json={"email": "second-user@example.com", "password": "Password123!"},
        timeout=5
    )

    if second.status_code == 409:
        pytest.skip("Static secondary user already exists from prior local run")

    second_id = second.json()["id"]

    login = requests.post(
        f"{base_url}/api/login",
        json={
            "email": registered_user["email"],
            "password": registered_user["password"]
        },
        timeout=5
    )
    token = login.json()["token"]

    r = requests.get(
        f"{base_url}/api/users/{second_id}",
        headers={"Authorization": f"Bearer {token}"},
        timeout=5
    )
    assert r.status_code == 403

@pytest.mark.security
@pytest.mark.regression
@pytest.mark.parametrize("email", [
    "' OR 1=1 --@example.com",
    "<script>alert(1)</script>@example.com",
])
def test_malicious_login_inputs_do_not_bypass_auth(base_url, email):
    r = requests.post(
        f"{base_url}/api/login",
        json={"email": email, "password": "anything"},
        timeout=5
    )
    assert r.status_code in (401, 422)
