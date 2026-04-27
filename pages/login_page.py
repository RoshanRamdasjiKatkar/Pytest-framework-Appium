from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from testdata import EMAIL, PASSWORD



class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        self.no_thanks = (AppiumBy.ID,"android:id/autofill_dialog_no")

        self.email_field = (AppiumBy.ID,"com.legrand.homecontrol:id/sign_in_view_email_text")

        self.password_field = (AppiumBy.ID,"com.legrand.homecontrol:id/sign_in_view_password_text")

        self.login_button = (AppiumBy.XPATH,"//android.widget.Button[@text='Log in']")

    def close_popup(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.no_thanks)).click()
        except:
            pass

    def enter_email(self, email):
        self.wait.until(EC.presence_of_element_located(self.email_field)).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(*self.password_field).send_keys(password)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.login_button)).click()