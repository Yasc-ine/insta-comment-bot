import os
import random
import time
from playwright.sync_api import Page, BrowserContext, TimeoutError
from config import Config

def random_delay(min_ms=500, max_ms=1500):
    time.sleep(random.randint(min_ms, max_ms) / 1000)

def save_session(context: BrowserContext):
    """Saves the current session state (cookies, localStorage) to a file."""
    try:
        context.storage_state(path=Config.SESSION_FILE)
        print(f"Session saved to {Config.SESSION_FILE}")
    except Exception as e:
        print(f"Failed to save session: {e}")

def load_session(context: BrowserContext) -> bool:
    """Loads session state if it exists."""
    if os.path.exists(Config.SESSION_FILE):
        try:
            # Note: storage_state is usually passed during context creation. 
            # If we are here, we might need to rely on the caller to have passed it.
            # But we can check if file exists to decide whether to skip login.
            print(f"Found session file: {Config.SESSION_FILE}")
            return True
        except Exception as e:
            print(f"Error loading session: {e}")
    return False

def login(page: Page, context: BrowserContext):
    """Handles the login flow."""
    
    # Navigate to home first to check if we are already logged in via session
    print("Navigating to Instagram...")
    page.goto(Config.BASE_URL, timeout=Config.LONG_TIMEOUT)
    random_delay(2000, 4000)

    # Check for specific element that indicates we are logged in (e.g., search icon, profile, or the absence of login form)
    # A good indicator is the 'Search' or 'Home' SVG aria-label or just checking URL structure not being accounts/login
    if "login" not in page.url:
        try:
            # Verify by waiting for a core element like the feed or nav bar
            page.wait_for_selector('svg[aria-label="Home"]', timeout=5000)
            print("Already logged in.")
            return True
        except TimeoutError:
            print("Session might be invalid or expired. Proceeding to login.")
    
    print("Logging in...")
    # Navigate to login page if not there
    if "login" not in page.url:
        page.goto(Config.LOGIN_URL)
        random_delay(2000, 3000)
    
    try:
        # Accept cookies if the dialog appears (EU specific, but good to handle)
        try:
            page.click('button:has-text("Allow all cookies")', timeout=2000)
            random_delay()
        except TimeoutError:
            pass

        # Enter Username
        page.fill(Config.USERNAME_INPUT, Config.USERNAME)
        random_delay(500, 1000)
        
        # Enter Password
        page.fill(Config.PASSWORD_INPUT, Config.PASSWORD)
        random_delay(500, 1000)
        
        # Click Login
        page.click(Config.LOGIN_BTN_SELECTOR)
        
        # Wait for navigation
        page.wait_for_url(Config.BASE_URL, timeout=Config.LONG_TIMEOUT)
        random_delay(3000, 5000)
        
        # Handle "Save Login Info" (Click Not Now)
        try:
            page.click('//div[text()="Not Now"]', timeout=5000)
            random_delay()
        except TimeoutError:
            try:
                page.click(Config.NOT_NOW_BTN, timeout=2000)
            except:
                pass

        # Handle "Turn on Notifications" (Click Not Now)
        try:
            page.click('//button[text()="Not Now"]', timeout=5000)
            random_delay()
        except TimeoutError:
             pass

        print("Login successful.")
        save_session(context)
        return True

    except Exception as e:
        print(f"Login failed: {e}")
        # Capture screenshot for debugging
        page.screenshot(path="login_failed.png")
        return False
