from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import logger
import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator, timeout=10):
        """找单个元素"""
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))

    def find_elements(self, locator, timeout=10):
        """找多个元素"""
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        logger.info(f"Clicking element: {locator}")
        self.find_element(locator).click()

    def send_keys(self, locator, text):
        logger.info(f"Typing '{text}' into {locator}")
        self.find_element(locator).send_keys(text)