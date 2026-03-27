from selenium.webdriver.common.by import By
from utils.helpers import wait_for_element


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get("https://the-internet.herokuapp.com/login")

    def enter_username(self, username):
        wait_for_element(self.driver, (By.ID, "username")).send_keys(username)

    def enter_password(self, password):
        wait_for_element(self.driver, (By.ID, "password")).send_keys(password)

    def click_login(self):
        wait_for_element(self.driver, (By.CSS_SELECTOR, "button[type='submit']")).click()

    def get_page_source(self):
        return self.driver.page_source