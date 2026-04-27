import pytest
import time
from playwright.sync_api import expect  # <--- Add this import
from pages.page_objects import PageObjects
from utils.data_reader_util import read_excel_data

excel_data = read_excel_data("testdata/testdata.xlsx")

# Fixed the string formatting and added "expected" to the parameters
@pytest.mark.sanity
@pytest.mark.regression
@pytest.mark.parametrize("testName, email, password, expected", excel_data)
def test_login(driver, testName, email, password, expected): # <--- Added arguments here
    pages = PageObjects(driver)

    pages.first_page.click_sign_in()
    pages.login_page.close_popup()
    
    # Use the 'email' and 'password' variables from your Excel data 
    # instead of the hardcoded EMAIL/PASSWORD constants
    pages.login_page.enter_email(email)
    pages.login_page.enter_password(password)
    pages.login_page.click_login()

    if expected == "success":
        # Make sure my_account_page is accessible via your PageObjects
        expect(pages.my_account_page.get_my_account_page_heading()).to_be_visible(timeout=3000)
    else:
        expect(pages.login_page.get_login_error()).to_be_visible(timeout=3000)

    time.sleep(5)