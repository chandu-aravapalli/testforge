import pytest
from pages.login_page import LoginPage

@pytest.mark.ui
@pytest.mark.smoke
def test_login_page_loads(page, base_url):
    login = LoginPage(page)
    login.open(base_url)
    assert page.locator("h1").inner_text() == "TestForge Demo"

@pytest.mark.ui
@pytest.mark.regression
def test_invalid_login_shows_error(page, base_url):
    login = LoginPage(page)
    login.open(base_url)
    login.login("nobody@example.com", "WrongPassword")
    login.result.wait_for()
    assert "Invalid credentials" in login.result.inner_text()
