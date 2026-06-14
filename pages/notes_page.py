"""Page object for note management actions in the application."""

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
from selenium.common.exceptions import TimeoutException

class NotesPage(BasePage):
    """Encapsulates note creation, edit, delete and validation actions."""

    ADD_NOTE_BUTTON = (By.XPATH,"//button[contains(normalize-space(.), 'Add Note')] | //a[contains(normalize-space(.), 'Add Note')]",)
    TITLE_INPUT = (By.ID, "title")
    DESCRIPTION_INPUT = (By.ID, "description")
    CREATE_BUTTON = (By.XPATH, "//button[text()='Create']")
    NOTE_TITLE = (By.CSS_SELECTOR,"[data-testid='note-card-title']")
    NOTE_DESCRIPTION = (By.XPATH,"//div[contains(@class,'card-body')]//p")
    EDIT_BUTTON = (By.XPATH,"(//button[text()='Edit'])[1]")
    UPDATE_BUTTON = (By.XPATH,"//button[text()='Save']")
    DELETE_BUTTON1 = (By.XPATH,"(//button[text()='Delete'])[1]")
    DELETE_BUTTON2 = (By.XPATH,"(//button[text()='Delete'])[2]")
    VALIDATION_MESSAGE = (By.XPATH,"//div[text()='Title is required']")

    def __init__(self, driver):
        super().__init__(driver)

    def click_add_note_button(self):
        try:
            self.scroll_to_element(self.ADD_NOTE_BUTTON)
            self.click_element(self.ADD_NOTE_BUTTON)
        except TimeoutException:
            element = self.wait.until(
                EC.presence_of_element_located(self.ADD_NOTE_BUTTON)
            )
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            self.driver.execute_script("arguments[0].click();", element)

    def enter_note_title(self, title):
        self.enter_text(self.TITLE_INPUT, title)

    def enter_note_description(self, description):
        self.enter_text(self.DESCRIPTION_INPUT, description)

    def click_create_button(self):
        self.click_element(self.CREATE_BUTTON)

    def get_note_title_locator(self, note_title):
        return (By.XPATH, f"//*[@data-testid='note-card-title' and normalize-space(.)='{note_title}']")

    def get_note_edit_button_locator(self, note_title):
        return (
            By.XPATH,
            f"//div[.//*[@data-testid='note-card-title' and normalize-space(.)='{note_title}']]//button[normalize-space(text())='Edit']",
        )

    def wait_for_note_title(self, note_title):
        def note_visible(driver):
            elements = driver.find_elements(*self.NOTE_TITLE)
            for element in elements:
                if element.is_displayed() and element.text.strip() == note_title:
                    return element
            return False

        return self.wait.until(note_visible)
    
    def get_all_note_titles(self):
        titles = self.driver.find_elements(*self.NOTE_TITLE)
        return [title.text.strip() for title in titles]
    
    def get_all_note_descriptions(self):
        descriptions = self.driver.find_elements(*self.NOTE_DESCRIPTION)
        return [desc.text for desc in descriptions]
    
    def refresh_page(self):
        self.driver.refresh()

    def is_note_present(self, note_title):
        titles = self.get_all_note_titles()
        return note_title in titles
    
    def click_edit_button(self, note_title=None):
        if note_title:
            edit_locator = self.get_note_edit_button_locator(note_title)
            self.scroll_to_element(edit_locator)
            self.driver.execute_script("window.scrollBy(0, -200);")
            self.click_element(edit_locator)
        else:
            self.scroll_to_element(self.EDIT_BUTTON)
            self.driver.execute_script("window.scrollBy(0, -200);")
            self.click_element(self.EDIT_BUTTON)

        self.wait_for_edit_form()

    def wait_for_edit_form(self):
        self.wait.until(EC.visibility_of_element_located(self.TITLE_INPUT))
        self.wait.until(EC.visibility_of_element_located(self.UPDATE_BUTTON))

    def clear_note_title(self):
        self.wait_for_edit_form()
        element = self.wait.until(EC.visibility_of_element_located(self.TITLE_INPUT))
        element.clear()

    def clear_note_description(self):
        element = self.wait.until(EC.visibility_of_element_located(self.DESCRIPTION_INPUT))
        element.clear()

    def click_update_button(self):
        self.click_element(self.UPDATE_BUTTON)

    def click_delete_button1(self):
        element = self.scroll_to_element(self.DELETE_BUTTON1)
        self.driver.execute_script("window.scrollBy(0, -150); arguments[0].click();", element)

    def click_delete_button2(self):
        element = self.scroll_to_element(self.DELETE_BUTTON2)
        self.driver.execute_script("window.scrollBy(0, -150); arguments[0].click();", element)

    def get_validation_message(self):
        return self.get_text(self.VALIDATION_MESSAGE)