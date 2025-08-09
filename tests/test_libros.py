from pages.librospage import LibrosPage
from utils.helpers import generate_random_string, take_screenshot

def test_add_book(browser):
    page = LibrosPage(browser)
    page.load()
    title = generate_random_string(prefix="Libro-")
    page.add_new_book(title, "Autor Prueba", "2025")
    assert page.is_book_in_table(title)

def test_search_book(browser):
    page = LibrosPage(browser)
    page.load()
    title = generate_random_string(prefix="Buscar-")
    page.add_new_book(title, "Autor X", "2025")
    page.search_book(title)
    assert page.is_book_in_table(title)

def test_edit_book(browser):
    page = LibrosPage(browser)
    page.load()
    original_title = generate_random_string(prefix="Original-")
    page.add_new_book(original_title, "Autor Original", "2020")
    new_title = original_title + "-Edit"
    page.edit_book(original_title, new_title, "Autor Editado", "2025")
    assert page.is_book_in_table(new_title)

def test_delete_book(browser):
    page = LibrosPage(browser)
    page.load()
    title = generate_random_string(prefix="Eliminar-")
    page.add_new_book(title, "Autor X", "2025")
    page.delete_book(title)
    browser.refresh()
    assert not page.is_book_in_table(title)
