"""Pytest configuration for browser fixtures and test reporting hooks."""

import pytest
import allure
from selenium.common.exceptions import WebDriverException

from utils.performance_helper import attach_trend_report
from utils.screenshot_helper import ScreenshotHelper

pytest_plugins = [
    "fixtures.browser_fixture"
]

total_test_count = 0
call_report_count = 0


def pytest_collection_modifyitems(session, config, items):
    global total_test_count
    total_test_count = len(items)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    global call_report_count

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("setup")
        if driver:
            try:
                screenshot = (
                    ScreenshotHelper
                    .capture_failure_screenshot(
                        driver,
                        item.name
                    )
                )

                allure.attach.file(
                    screenshot,
                    name="Failure Screenshot",
                    attachment_type=
                    allure.attachment_type.PNG
                )
            except WebDriverException:
                # Browser session may already be invalid or closed.
                pass

    if report.when == "call":
        call_report_count += 1
        if call_report_count == total_test_count:
            attach_trend_report()