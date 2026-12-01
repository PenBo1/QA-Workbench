"""The chosen app must provide a deterministic button and result observation."""

import os
import json
from pathlib import Path
from urllib.parse import urlsplit

import pytest
from appium import webdriver
from appium.options.common import AppiumOptions
from appium.webdriver.client_config import AppiumClientConfig
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as conditions
from selenium.webdriver.support.ui import WebDriverWait

pytestmark = pytest.mark.native


@pytest.fixture
def native_profile():
    profile_file = os.environ.get("QA_NATIVE_PROFILE")
    if not profile_file:
        pytest.fail("Set QA_NATIVE_PROFILE to a configured config/*.local.json file.")
    with Path(profile_file).open(encoding="utf-8") as stream:
        return json.load(stream)


@pytest.fixture
def native_session(native_profile):
    server = os.environ.get("QA_APPIUM_URL", "http://127.0.0.1:4723")
    address = urlsplit(server)
    if address.scheme not in {"http", "https"} or not address.hostname:
        pytest.fail("QA_APPIUM_URL must identify the selected Appium server")
    options = AppiumOptions().load_capabilities(native_profile["capabilities"])
    client_config = AppiumClientConfig(remote_server_addr=server, timeout=30)
    driver = webdriver.Remote(options=options, client_config=client_config)
    try:
        yield driver
    finally:
        driver.quit()


def test_action_updates_visible_result(native_session, native_profile):
    scenario = native_profile["scenario"]
    wait = WebDriverWait(native_session, 10)
    result = (AppiumBy.ACCESSIBILITY_ID, scenario["result_id"])

    def visible_value(driver):
        element = driver.find_element(*result)
        if element.is_displayed():
            return element.get_attribute(scenario["attribute"])
        return None

    # A pre-existing success message must not satisfy the post-click checkpoint.
    assert scenario["before"] != scenario["after"]
    wait.until(lambda d: visible_value(d) == scenario["before"], "Unexpected initial result")
    action = (AppiumBy.ACCESSIBILITY_ID, scenario["action_id"])
    wait.until(conditions.element_to_be_clickable(action)).click()
    wait.until(lambda d: visible_value(d) == scenario["after"], "Expected result after the action")
