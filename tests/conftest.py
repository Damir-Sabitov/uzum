import pytest
from selenium.webdriver.chrome.options import Options
from selenium import webdriver


@pytest.fixture(scope="session")
def browser_open():
    options = Options()
    driver = webdriver.Chrome(options=options)
    driver.get("https://uzum.uz/ru")
    yield driver
    driver.quit()
