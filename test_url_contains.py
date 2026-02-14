import os
from playwright.sync_api import sync_playwright

def test_url_contains():
    target_url = os.getenv("TARGET_URL", "https://www.google.com")
    expected = os.getenv("EXPECTED_SUBSTRING", "google").lower()
    output_file = os.getenv("OUTPUT_FILE", "output.txt")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto(target_url)
        current_url = page.url

        assert expected in current_url.lower(), f"Expected '{expected}' in '{current_url}'"

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(current_url)

        browser.close()
