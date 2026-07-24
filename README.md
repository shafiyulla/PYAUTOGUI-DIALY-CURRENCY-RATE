from playwright.sync_api import sync_playwright
import os

screenshot_path = os.path.join(os.getcwd(), "live_score.png")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=500)

    page = browser.new_page()

    # Open Cricbuzz
    page.goto(
        "https://www.cricbuzz.com/",
        wait_until="domcontentloaded",
        timeout=60000
    )

    # Wait for homepage
    page.wait_for_selector("body")

    # Click first live match
    page.locator("a[href*='live-cricket-scores']").first.click()

    # Wait until URL changes
    page.wait_for_url("**/live-cricket-scores/**", timeout=30000)

    # Wait for score page to render
    page.wait_for_selector("body", timeout=30000)

    # Small delay for score to load
    page.wait_for_timeout(3000)

    # Screenshot
    page.screenshot(path=screenshot_path, full_page=True)

    print("Screenshot saved:", screenshot_path)

    browser.close()
