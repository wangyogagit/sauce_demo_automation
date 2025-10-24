import pytest
from utils.driver_factory import get_driver
from utils.logger import logger
import yaml

with open("config/config.yaml") as f:
    config = yaml.safe_load(f)


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="chrome/firefox/edge")


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")
    driver = get_driver(browser)
    driver.get(config["base_url"])
    yield driver
    driver.quit()