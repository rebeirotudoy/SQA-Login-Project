
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By


BASE_URL = "http://127.0.0.1:5000"


@pytest.fixture
def driver():

    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.implicitly_wait(5)

    yield browser

    browser.quit()


@pytest.mark.parametrize(
    "username, password, expected_success",
    [
        ("admin", "12345", True),
        ("admin", "99999", False),
        ("user", "12345", False),
        ("admin", "", False),
        ("", "12345", False),
        ("", "", False),
        ("ADMIN", "12345", False),
        ("admin", "abcde", False)
    ],
    ids=[
        "TC-01-valid-credentials",
        "TC-02-invalid-password",
        "TC-03-invalid-username",
        "TC-04-empty-password",
        "TC-05-empty-username",
        "TC-06-empty-fields",
        "TC-07-uppercase-username",
        "TC-08-invalid-text-password"
    ]
)
def test_login(driver, username, password, expected_success):

    driver.get(BASE_URL)

    driver.find_element(
        By.ID, "username"
    ).send_keys(username)

    driver.find_element(
        By.ID, "password"
    ).send_keys(password)

    driver.find_element(
        By.ID, "login-btn"
    ).click()

    actual_success = len(
        driver.find_elements(
            By.ID, "dashboard-title"
        )
    ) > 0

    assert actual_success == expected_success, (
        f"Expected login success: {expected_success}, "
        f"Actual login success: {actual_success}"
    )

    if not expected_success:

        error = driver.find_element(
            By.ID, "error-message"
        ).text

        expected_error = (
            "All fields are required."
            if not username or not password
            else "Invalid username or password."
        )

        assert error == expected_error
