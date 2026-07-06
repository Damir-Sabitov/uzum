from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from dataclasses import dataclass
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException




@dataclass
class StartPage:
    driver: WebDriver

    def click_catalouge(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(
            (By.XPATH, '//*[@data-test-id="button__catalog"]'))).click()

    def click_item(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(
            (By.XPATH, "//*[text()='Бытовая техника']"))).click()

    def add_cart(self):
        locator = (By.CSS_SELECTOR, "[data-test-id='product-card__cart']")

        for _ in range(5):
            try:
                button = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable(locator)
                )
                button.click()
                return
            except StaleElementReferenceException:
                pass

        raise Exception("Не удалось нажать кнопку")


    def enter_cart(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR,"#cart-button"))).click()

    def get_number_of_item_in_cart(self):
        element=WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(
            (By.CSS_SELECTOR,".products-in-cart-count")))
        return element.text










