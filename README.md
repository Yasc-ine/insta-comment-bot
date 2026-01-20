# Instagram Automation Bot

A Playwright-based Python bot that automates Instagram interactions. It monitors a specific user (e.g., Ronaldo) for new posts and automatically comments on them.

## Features
- **Secure Login**: Handles authentication and saves session state to avoid repeated logins.
- **Monitoring**: Checks a target user's profile for new posts.
- **Auto-Comment**: Detects the latest post and leaves a comment.
- **Anti-Bot**: Includes random delays and human-like interactions to reduce detection risk.

## Installation

1.  Create a virtual environment:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    playwright install chromium
    ```

## Configuration

1.  Rename `.env` (already created) and fill in your credentials:
    ```properties
    INSTAGRAM_USERNAME=your_username
    INSTAGRAM_PASSWORD=your_password
    TARGET_USER=cristiano
    ```

## Usage

Run the bot:
```bash
python main.py
```
*Note: The first run will open a browser window for you to verify the login if necessary. Subsequent runs will use the saved session.*

## Disclaimer
This tool is for educational purposes. Automating Instagram interactions violates their Terms of Service and can lead to account suspension. Use at your own risk.
