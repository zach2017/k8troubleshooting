"""Optional Playwright smoke test. Install Playwright and trust lab CA first."""

from playwright.sync_api import sync_playwright
from pathlib import Path

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://home.demo.local:8443/")
    page.get_by_text("View products").click()
    page.locator("#username").fill("admin")
    page.locator("#password").fill(Path("lab-tls/admin.password").read_text())
    page.locator("#kc-login").click()
    page.get_by_text("View products").wait_for()
    page.goto("https://admin.demo.local:8443/")
    page.get_by_text("Administrator access verified.", exact=False).wait_for()
    page.goto("https://app.demo.local:8443/products")
    page.get_by_text("Milk", exact=False).wait_for()
    browser.close()
