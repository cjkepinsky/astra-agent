"""Offline browser check for the local ticket-availability simulation."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True)
    context = browser.new_context(offline=True, viewport={"width": 1080, "height": 780})
    page = context.new_page()
    errors, requests = [], []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("request", lambda request: requests.append(request.url) if not request.url.startswith("file:") else None)
    page.goto((root / "index.html").as_uri())

    def verify_state():
        assert page.locator("tbody td:nth-child(2)").all_text_contents() == list("02201")
        assert page.locator(".clock").all_text_contents() == ["08:01", "08:04"]
        assert page.locator(".note b").all_text_contents() == ["2 wolne miejsca", "1 wolne miejsce"]

    verify_state()
    for index, expected_alerts in enumerate([0, 1, 1, 1, 2], 1):
        page.click("#step")
        assert page.locator("tbody tr").count() == index
        assert page.locator(".note").count() == expected_alerts
    verify_state()

    page.click("#play")
    page.click("#play")
    expect(page.locator("#play")).to_contain_text("Wznów")
    page.click("#play")
    expect(page.locator("#progress")).to_contain_text("koniec", timeout=8500)
    verify_state()
    page.click("#play")
    page.click("#end")
    verify_state()

    for width in [320, 390, 768, 1080]:
        page.set_viewport_size({"width": width, "height": 780})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width

    assert not errors and not requests, (errors, requests)
    print("OK: state changes, alerts, playback, responsive layouts; no JS errors or network requests")
    browser.close()
