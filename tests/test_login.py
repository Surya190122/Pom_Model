from selenium import webdriver
from Pages.login_page import LoginPage
import pytest
import time

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    yield driver

    driver.quit()

def test_valid_login(driver):

    login = LoginPage(driver)

    # perform actions
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()
    assert "inventory" in driver.current_url
    time.sleep(3)

def test_invalid_login1(driver):

    login = LoginPage(driver)

    # perform actions
    login.enter_username("standard_useor")
    login.enter_password("secret_sauce")
    login.click_login()
    assert "Epic sadface" in login.get_error_message()

def test_invalid_login3(driver):

    login = LoginPage(driver)

    # perform actions
    login.enter_username("standard_user")
    login.enter_password("secret_saucoe")
    login.click_login()
    assert "Epic sadface" in login.get_error_message()

def test_invalid_login4(driver):

    login = LoginPage(driver)

    # perform actions
    login.enter_username("")
    login.enter_password("secret_sauce")
    login.click_login()
    assert "Epic sadface" in login.get_error_message()


