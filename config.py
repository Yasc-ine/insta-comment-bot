import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    USERNAME = os.getenv('INSTAGRAM_USERNAME')
    PASSWORD = os.getenv('INSTAGRAM_PASSWORD')
    TARGET_USER = os.getenv('TARGET_USER', 'cristiano')
    SESSION_FILE = os.getenv('SESSION_FILE', 'session.json')
    
    # Instagram URLs
    BASE_URL = 'https://www.instagram.com/'
    LOGIN_URL = 'https://www.instagram.com/accounts/login/'
    
    # Timeouts (in milliseconds)
    DEFAULT_TIMEOUT = 10000
    LONG_TIMEOUT = 30000
    
    # Selectors (Subject to change as IG updates their UI)
    # These are illustrative; we might need more robust selector strategies
    LOGIN_BTN_SELECTOR = 'button[type="submit"]'
    USERNAME_INPUT = 'input[name="username"]'
    PASSWORD_INPUT = 'input[name="password"]'
    NOT_NOW_BTN = '//button[text()="Not Now"]'
    
    # Anti-bot settings
    MIN_DELAY = 2000
    MAX_DELAY = 5000
