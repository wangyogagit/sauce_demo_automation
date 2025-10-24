import os
import glob
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from utils.logger import logger
import yaml

with open("config/config.yaml", encoding="utf-8") as f:
    config = yaml.safe_load(f)


def get_driver(browser_name=None):
    """支持 chrome/firefox/edge，默认 chrome"""
    browser = browser_name or config.get("browser", "chrome").lower()
    headless = config.get("headless", False)

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless")
        path = ChromeDriverManager().install()
        exe_path = path if os.path.isfile(path) else os.path.join(path, "chromedriver.exe")
        driver = webdriver.Chrome(service=ChromeService(exe_path), options=options)

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        path = GeckoDriverManager().install()
        driver = webdriver.Firefox(service=FirefoxService(path), options=options)

    elif browser == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless")
        path = EdgeChromiumDriverManager().install()
        driver = webdriver.Edge(service=EdgeService(path), options=options)

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.implicitly_wait(config["implicit_wait"])
    logger.info(f"WebDriver initialized [{browser}]")
    return driver