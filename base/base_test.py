
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from config.config import Config
from utils.logger import get_logger
from utils.screenshot import take_screenshot

class BaseTest:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, Config.WAIT_TIME)
        self.driver.get(Config.BASE_URL)
        self.logger = get_logger()
        yield
        self.driver.quit()

    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_makereport(self, item, call):
        outcome = yield
        rep = outcome.get_result()
        if rep.when == "call" and rep.failed:
            path = take_screenshot(item.instance.driver, item.name)
            allure.attach.file(path, name="Failure Screenshot",
                               attachment_type=allure.attachment_type.PNG)
