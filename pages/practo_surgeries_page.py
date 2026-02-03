
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time

class PractoSurgeriesPage:

    def __init__(self, driver, wait, logger):
        self.driver = driver
        self.wait = wait
        self.logger = logger

    SURGERIES = (By.XPATH, "//div[normalize-space()='Surgeries']")
    CITY_DROPDOWN = (By.XPATH, "//img[@alt='Arrow Down']")
    HYD_RADIO = (By.XPATH, "/html/body/div/main/div/div[4]/div[2]/div/div[2]/div/div[2]/div/div/div[4]/div[2]/div/label/span")
    AILMENT_DROPDOWN = (By.XPATH, "/html/body/div/main/div/div[4]/div[2]/div/div[1]/div[2]/div/div/span[2]/span/img")
    CATEGORY = (By.XPATH, "/html/body/div/main/div/div[4]/div[2]/div/div[3]/div/div[2]/div[1]/div/div[2]/div[1]/p")
    SEARCH_BOX = (By.XPATH, "/html/body/div/main/div/div[4]/div[2]/div/div[3]/div/div[2]/div[2]/div/div[1]/div/input")
    SURGERY_RADIO = (By.XPATH, "/html/body/div/main/div/div[4]/div[2]/div/div[3]/div/div[2]/div[2]/div/div[2]/div/div[1]/div[2]/div/label/span")
    NAME = (By.XPATH, "/html/body/div/main/div/div[4]/div[2]/div/div[1]/div[3]/div/input")
    CONTACT = (By.XPATH, "/html/body/div/main/div/div[4]/div[2]/div/div[1]/div[4]/div/input")
    BOOK = (By.XPATH, "/html/body/div/main/div/div[4]/div[2]/div/div[1]/button")

    def open_surgeries(self):
        self.logger.info("Opening Surgeries section")
        self.driver.find_element(*self.SURGERIES).click()
        time.sleep(3)

    def select_city(self):
        self.wait.until(EC.element_to_be_clickable(self.CITY_DROPDOWN)).click()
        radio = self.wait.until(EC.element_to_be_clickable(self.HYD_RADIO))
        self.driver.execute_script("arguments[0].click();", radio)
        time.sleep(2)

    def select_ailment_and_category(self, ailment):
        self.wait.until(EC.presence_of_element_located(self.AILMENT_DROPDOWN)).click()
        time.sleep(3)
        cat = self.wait.until(EC.presence_of_element_located(self.CATEGORY))
        self.driver.execute_script("arguments[0].click();", cat)
        time.sleep(3)
        box = self.wait.until(EC.presence_of_element_located(self.SEARCH_BOX))
        box.send_keys(ailment)
        time.sleep(2)
        surg = self.wait.until(EC.presence_of_element_located(self.SURGERY_RADIO))
        self.driver.execute_script("arguments[0].click();", surg)

    def enter_user_details(self, name, contact):
        self.wait.until(EC.presence_of_element_located(self.NAME)).send_keys(name)
        time.sleep(2)
        self.wait.until(EC.presence_of_element_located(self.CONTACT)).send_keys(contact)

    def book(self):
        self.wait.until(EC.presence_of_element_located(self.BOOK)).click()
        time.sleep(3)
