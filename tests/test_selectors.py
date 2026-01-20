import pytest
from playwright.sync_api import sync_playwright
from config import Config

def test_login_page_selectors():
    """
    Verifies that the login page loads and contains expected fields.
    Does not actually log in.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        try:
            page.goto(Config.LOGIN_URL, timeout=Config.LONG_TIMEOUT)
            
            # Check for username input
            username = page.wait_for_selector(Config.USERNAME_INPUT, timeout=Config.DEFAULT_TIMEOUT)
            assert username is not None, "Username input not found"
            
            # Check for password input
            password = page.wait_for_selector(Config.PASSWORD_INPUT, timeout=Config.DEFAULT_TIMEOUT)
            assert password is not None, "Password input not found"
            
            # Check for login button
            login_btn = page.wait_for_selector(Config.LOGIN_BTN_SELECTOR, timeout=Config.DEFAULT_TIMEOUT)
            assert login_btn is not None, "Login button not found"
            
        except Exception as e:
            pytest.fail(f"Selector check failed: {e}")
        finally:
            browser.close()

# Note: Testing profile page selectors essentially requires login due to Instagram's restrictions.
# We can't easily test monitor_user without a valid session.
