import pytest
from selenium import webdriver
from pages.login_page import LoginPage
import time


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_login_success(driver):
    login = LoginPage(driver)
    login.open()

    login.enter_username("tomsmith")
    login.enter_password("SuperSecretPassword!")
    login.click_login()

    assert "Secure Area" in login.get_page_source()

def test_login_fail(driver):
    login = LoginPage(driver)
    login.open()

    login.enter_username("wronguser")
    login.enter_password("wrongpass")
    login.click_login()

    # Force failure
    assert "Success" in login.get_page_source()