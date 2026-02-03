
import allure
from base.base_test import BaseTest
from pages.practo_surgeries_page import PractoSurgeriesPage
from utils.excel_reader import ExcelReader
from config.config import Config

class TestPractoBooking(BaseTest):

    @allure.feature("Practo Surgery Booking Flow")
    def test_booking_flow(self):
        excel = ExcelReader(Config.EXCEL_FILE_PATH, Config.EXCEL_SHEET_NAME)
        data = excel.get_test_data()

        page = PractoSurgeriesPage(self.driver, self.wait, self.logger)
        page.open_surgeries()

        for ailment, name, contact in data:
            with allure.step(f"Booking for {name}"):
                page.select_city()
                page.select_ailment_and_category(ailment)
                page.enter_user_details(name, contact)
                page.book()
