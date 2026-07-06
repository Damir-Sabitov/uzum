from pages import start_page
from pages.start_page import StartPage



def test_add_to_cart(browser_open):
    page=StartPage(browser_open)
    page.click_catalouge()
    page.click_item()
    page.add_cart()
    page.enter_cart()
    assert page.get_number_of_item_in_cart()=='1'