import sys
from playwright.sync_api import sync_playwright
from config import Config
from auth import login, load_session
from bot import monitor_user, comment_on_post, random_delay
import time

def main():
    print("Starting Instagram Bot...")
    
    with sync_playwright() as p:
        # Launch browser
        # headless=False to handle potential CAPTCHAs manually initially and for demo
        browser = p.chromium.launch(headless=False)
        
        # Create context with storage state if available
        context_args = {}
        import os
        if os.path.exists(Config.SESSION_FILE):
             context_args['storage_state'] = Config.SESSION_FILE
        
        context = browser.new_context(**context_args)
        page = context.new_page()
        
        # Login
        if not login(page, context):
            print("Fatal: Could not log in.")
            browser.close()
            sys.exit(1)
            
        print("Login verified. Starting monitoring loop...")
        
        target_user = Config.TARGET_USER
        last_processed_post = None
        
        # Comments to rotate
        comments = [
            "Great post! 🔥",
            "Amazing! 🙌",
            "Legend! ⚽️",
            "SiiiUUU! 🐐"
        ]
        import random
        
        try:
            while True:
                new_post_url = monitor_user(page, target_user, last_processed_post)
                
                if new_post_url:
                    print(f"New post found! Processing: {new_post_url}")
                    
                    comment_text = random.choice(comments)
                    if comment_on_post(page, new_post_url, comment_text):
                        last_processed_post = new_post_url
                        print("Successfully commented.")
                    else:
                        print("Failed to comment.")
                        
                    # Go back to profile or wait
                    random_delay(5000, 10000)
                
                # Wait before next check
                # For testing, we do short intervals. For prod, should be longer (e.g., 5-10 mins)
                print("Waiting for next check...")
                wait_time = random.randint(Config.MIN_DELAY, Config.MAX_DELAY) * 2 # Increase wait for loop
                # To make it realistic, wait minutes not seconds
                # time.sleep(300) 
                time.sleep(wait_time / 1000)
                
        except KeyboardInterrupt:
            print("Stopping bot...")
        except Exception as e:
            print(f"Unexpected error: {e}")
        finally:
            browser.close()

if __name__ == "__main__":
    main()
