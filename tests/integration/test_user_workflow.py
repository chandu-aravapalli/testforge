import pytest
import requests

@pytest.mark.integration
@pytest.mark.regression
def test_register_login_and_fetch_profile(base_url, registered_user):
    login = requests.post(
        f"{base_url}/api/login",
        json={
            "email": registered_user["email"],
            "password": registered_user["password"]
        },
        timeout=5
    )
    assert login.status_code == 200

    token = login.json()["token"]
    user_id = login.json()["user"]["id"]

    profile = requests.get(
        f"{base_url}/api/users/{user_id}",
        headers={"Authorization": f"Bearer {token}"},
        timeout=5
    )

    assert profile.status_code == 200
    assert profile.json()["email"] == registered_user["email"]
