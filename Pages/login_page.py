from selenium.webdriver.common.by import By


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
    
    #Actions
    def enter_username(self, username):
        self.driver.find_element(By.ID, "user-name").send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(By.ID, "password").send_keys(password)

    def click_login(self):
        self.driver.find_element(By.ID,"login-button").click()

    def get_error_message(self):
        return self.driver.find_element(
            By.CLASS_NAME,
            "error-message-container"
        ).text

