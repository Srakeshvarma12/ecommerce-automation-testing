from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductsPage(BasePage):

    ADD_TO_CART_BTN = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def add_product_to_cart(self):
        self.driver.find_element(*self.ADD_TO_CART_BTN).click()

    def go_to_cart(self):
        self.driver.find_element(*self.CART_ICON).click()
