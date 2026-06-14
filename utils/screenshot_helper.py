"""Helper for taking and attaching screenshots during test execution."""

import os
from datetime import datetime

class ScreenshotHelper:
    """Provides screenshot capture utilities for tests."""

    SCREENSHOT_DIR = "screenshots"

    @staticmethod
    def _normalize_name(name):
        """Normalize screenshot file names to safe filesystem paths."""
        safe_name = "".join(
            c if c.isalnum() or c in (" ", "-", "_") else "_"
            for c in str(name)
        ).strip()
        return safe_name.replace(" ", "_") or "screenshot"

    @staticmethod
    def ensure_screenshot_dir():
        os.makedirs(ScreenshotHelper.SCREENSHOT_DIR, exist_ok=True)
        return ScreenshotHelper.SCREENSHOT_DIR

    @staticmethod
    def capture_screenshot(driver, test_name):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_dir = ScreenshotHelper.ensure_screenshot_dir()
        screenshot_name = ScreenshotHelper._normalize_name(test_name)
        path = os.path.join(screenshot_dir, f"{screenshot_name}_{timestamp}.png")
        driver.save_screenshot(path)
        return path

    @staticmethod
    def take_screenshot(driver, message="screenshot"):
        return ScreenshotHelper.capture_screenshot(driver, message)

    @staticmethod
    def capture_failure_screenshot(driver, test_name):
        """Capture a screenshot for a failed test and return the file path."""
        return ScreenshotHelper.take_screenshot(driver, test_name)