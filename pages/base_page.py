"""Reusable page object base class with common browser interactions."""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    """Base page object for shared UI actions and wait helpers."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def dismiss_ads(self):
        """Remove full-screen ad iframes (e.g. Google Ads) and grippy-host overlays
        that intercept clicks on the actual page elements."""
        self.driver.execute_script("""
            // Remove full-viewport ad iframes (aswift_*)
            document.querySelectorAll('iframe[id^="aswift_"]').forEach(el => el.remove());
            // Remove grippy-host overlay (Chrome DevTools panel handle)
            document.querySelectorAll('div.grippy-host').forEach(el => el.remove());
        """)

    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        # Scroll element to centre of viewport so overlays are less likely to block clicks.
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', inline: 'nearest'});", element
        )
        self.dismiss_ads()
        try:
            element.click()
        except Exception:
            # Final fallback: JavaScript click bypasses overlay hit-testing.
            self.driver.execute_script("arguments[0].click();", element)

    def enter_text(self, locator, text):
        """Wait for an input and enter the provided text reliably."""

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        self.driver.execute_script("arguments[0].focus();", element)
        element.clear()
        element.send_keys(text)
        self.wait.until(lambda d: element.get_attribute("value") == text)

    def scroll_to_element(self, locator):

        try:
            element = self.wait.until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            element = self.wait.until(
                EC.presence_of_element_located(locator)
            )

        self.driver.execute_script(
            "const el = arguments[0]; const y = el.getBoundingClientRect().top + window.pageYOffset - 140; window.scrollTo({top: Math.max(y, 0), behavior: 'instant'});",
            element,
        )
        return element

    def wait_for_element(self, locator, condition=EC.visibility_of_element_located, timeout=None):
        wait = WebDriverWait(self.driver, timeout or 20)
        return wait.until(condition(locator))

    def get_text(self, locator):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        return element.text

    def is_element_visible(self, locator):

        try:
            self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            return True

        except:
            return False
        
    def find_element(self, locator):

        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )
    
    def scroll_to_end(self):

        self.driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )