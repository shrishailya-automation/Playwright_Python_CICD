
from playwright.sync_api import Page, expect

def test_TC001_homepage_title(page: Page):
    # Step 1: Open the website
    page.goto("https://playwright.dev/")

    # Step 2: Verify the page title
    expect(page).to_have_title(
        "Fast and reliable end-to-end testing for modern web apps | Playwright"
    )
