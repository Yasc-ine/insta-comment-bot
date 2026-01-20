from playwright.sync_api import Page, TimeoutError
from config import Config
from auth import random_delay
import time

def get_latest_post_url(page: Page) -> str:
    """
    Extracts the URL of the latest post from a user's profile.
    Attempts to skip pinned posts if possible.
    """
    print("Checking for latest post...")
    
    # Wait for the images grid to load
    # Usually, posts are in an 'article' tag
    try:
        page.wait_for_selector('article', timeout=Config.DEFAULT_TIMEOUT)
    except TimeoutError:
        print("Could not find post grid.")
        return None

    # Get all post links in the first row (usually first 3 items)
    # The selector for a post link in the grid is usually an 'a' tag inside the article
    # We can be broader: 'article a[href^="/p/"]'
    post_links = page.query_selector_all('article a[href^="/p/"]')
    
    if not post_links:
        print("No posts found.")
        return None

    # Iterate through the first few posts to find the first non-pinned one
    # or just return the first one if we can't distinguish.
    # Pinned posts usually have a pin icon.
    
    for i, link in enumerate(post_links[:3]):
        # Check if this container has a "Pinned post" icon
        # We need to look inside the parent or the link itself for the SVG
        pinned_icon = link.query_selector('svg[aria-label="Pinned post"]')
        
        if pinned_icon:
            print(f"Skipping pinned post at index {i}")
            continue
        
        # Found a non-pinned post (or the first one available)
        url = link.get_attribute('href')
        full_url = Config.BASE_URL.rstrip('/') + url
        print(f"Found latest post: {full_url}")
        return full_url

    # If all top posts are pinned (unlikely) or we couldn't detect properly,
    # just return the first one.
    if post_links:
        url = post_links[0].get_attribute('href')
        return Config.BASE_URL.rstrip('/') + url
        
    return None

def monitor_user(page: Page, target_user: str, last_processed_url: str = None):
    """
    Navigates to the user's profile and checks for a new post.
    Returns the URL of the new post if found and different from last_processed_url.
    """
    profile_url = f"{Config.BASE_URL}{target_user}/"
    
    # Only navigate if not already there to save bandwidth/looks human
    if page.url != profile_url:
        print(f"Navigating to {target_user}'s profile...")
        page.goto(profile_url, timeout=Config.LONG_TIMEOUT)
        random_delay(3000, 5000)
    else:
        print("Already on profile, reloading...")
        page.reload()
        random_delay(3000, 5000)

    try:
        latest_url = get_latest_post_url(page)
        
        if latest_url and latest_url != last_processed_url:
            print(f"NEW POST DETECTED: {latest_url}")
            return latest_url
        elif latest_url == last_processed_url:
            print("No new posts.")
        
    except Exception as e:
        print(f"Error checking profile: {e}")
        
    return None

def comment_on_post(page: Page, post_url: str, comment_text: str):
    """
    Navigates to a post (if not already there) and leaves a comment.
    """
    print(f"Navigating to post: {post_url}")
    page.goto(post_url)
    random_delay(3000, 5000)
    
    try:
        # Click the comment text area
        # Selector for comment area: 'textarea[aria-label="Add a comment…"]'
        # Note: selectors change, might need robust fallbacks
        comment_box = page.wait_for_selector('textarea[aria-label="Add a comment…"]', timeout=Config.DEFAULT_TIMEOUT)
        
        if comment_box:
            comment_box.click()
            random_delay(1000, 2000)
            
            # Type the comment
            print(f"Typing comment: {comment_text}")
            page.type('textarea[aria-label="Add a comment…"]', comment_text, delay=100) # delay makes it look human
            random_delay(1000, 2000)
            
            # Click Post button
            # Usually a button with text "Post"
            post_btn = page.query_selector('button:has-text("Post")')
            
            if post_btn:
                post_btn.click()
                print("Comment posted!")
                random_delay(3000, 5000) # extensive wait to ensure it processes
                
                # Check for "could not post" errors?
                # For now assume success if no crash
                return True
            else:
                print("Could not find Post button.")
        else:
            print("Could not find comment box.")
            
    except Exception as e:
        print(f"Error commenting: {e}")
        page.screenshot(path="comment_error.png")
        
    return False
