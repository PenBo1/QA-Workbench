import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.web


def test_desktop_keyboard_checkout(page, order_service_url):
    page.goto(order_service_url)
    field = page.get_by_role("spinbutton", name="Remaining minutes")
    field.fill("120")
    field.press("Tab")
    button = page.get_by_role("button", name="Upgrade to B")
    expect(button).to_be_focused()
    button.press("Enter")
    expect(page.get_by_role("status")).to_have_text("Plan B · Credit 12.00")


def test_mobile_web_checkout(playwright, new_context, browser_name, order_service_url):
    if browser_name == "firefox":
        pytest.skip("This example uses a mobile emulation profile supported by Chromium and WebKit")
    profile = "iPhone 13" if browser_name == "webkit" else "Pixel 7"
    context = new_context(**playwright.devices[profile])
    page = context.new_page()
    page.goto(order_service_url)
    page.get_by_role("spinbutton", name="Remaining minutes").fill("1441")
    page.get_by_role("button", name="Upgrade to B").tap()
    expect(page.get_by_role("status")).to_have_text("Plan B · Credit 24.00")
    assert page.evaluate(
        "document.documentElement.scrollWidth <= document.documentElement.clientWidth"
    ), "The page overflows the mobile viewport horizontally"
