from pages.login_page import LoginPage
from pages.first_page import FirstPage


class PageObjects:

    def __init__(self, driver):
        self.login_page = LoginPage(driver)
        self.first_page = FirstPage(driver)
        