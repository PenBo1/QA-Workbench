"""Browser checks for the local QA Workbench demo."""

import os

import pytest
from playwright.sync_api import expect


@pytest.mark.parametrize(("minutes", "expected", "width"), [
    pytest.param("120", "Plan B · Credit 12.00", 1280, id="UI-01-desktop"),
    pytest.param("1441", "Plan B · Credit 24.00", 375, id="UI-02-narrow"),
])
def test_upgrade_feedback(page, minutes, expected, width):
    page.set_viewport_size({"width": width, "height": 812})
    page.goto(os.environ["QA_DEMO_URL"])
    field = page.get_by_role("spinbutton", name="Remaining minutes")
    field.fill(minutes)
    field.press("Tab")
    button = page.get_by_role("button", name="Upgrade to B")
    expect(button).to_be_focused()
    button.press("Enter")
    expect(page.get_by_role("status")).to_have_text(expected)


def test_service_error_is_visible(page):
    page.route("**/orders", lambda route: route.fulfill(status=503, body="Unavailable"))
    page.goto(os.environ["QA_DEMO_URL"])
    page.get_by_role("button", name="Upgrade to B").click()
    expect(page.get_by_role("status")).to_have_text("Upgrade unavailable")
