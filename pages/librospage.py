from selenium.webdriver.common.by import By
from .basepage import BasePage

class LibrosPage(BasePage):
    ADD_BOOK_BTN = (By.ID, "add-book")
    TITLE_INPUT = (By.ID, "title")
    AUTHOR_INPUT = (By.ID, "author")
    YEAR_INPUT = (By.ID, "year")
    SAVE_BTN = (By.ID, "save-book")
    SEARCH_INPUT = (By.ID, "search")
    BOOK_TABLE_ROWS = (By.CSS_SELECTOR, "#books-table tbody tr")
    ALERT = (By.CLASS_NAME, "alert")

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.url = "http://127.0.0.1:5000/libros"

    def load(self):
        self.visit(self.url)

    def add_new_book(self, title, author, year):
        self.click(self.ADD_BOOK_BTN)
        self.type(self.TITLE_INPUT, title)
        self.type(self.AUTHOR_INPUT, author)
        self.type(self.YEAR_INPUT, year)
        self.click(self.SAVE_BTN)

    def is_book_in_table(self, title):
        rows = self.finds(self.BOOK_TABLE_ROWS)
        for row in rows:
            if title in row.text:
                return True
        return False

    def get_alert_message(self):
        return self.get_text(self.ALERT)

    def search_book(self, title):
        self.type(self.SEARCH_INPUT, title)

    def edit_book(self, original_title, new_title, new_author, new_year):
        edit_btn = (By.XPATH, f"//tr[td[contains(text(), '{original_title}')]]//button[contains(@class, 'edit')]")
        self.click(edit_btn)
        self.type(self.TITLE_INPUT, new_title)
        self.type(self.AUTHOR_INPUT, new_author)
        self.type(self.YEAR_INPUT, new_year)
        self.click(self.SAVE_BTN)

    def delete_book(self, title):
        delete_btn = (By.XPATH, f"//tr[td[contains(text(), '{title}')]]//button[contains(@class, 'delete')]")
        self.click(delete_btn)
