import os


class Config:
    BASE_URL = "https://www.practo.com"
    BROWSER = "chrome"
    WAIT_TIME = 5
    # Excel Config (Dynamic Project Path)
    PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    EXCEL_FILE_PATH = os.path.join(PROJECT_ROOT, "TEST_DATASHEET", "practo_data99.xlsx")
    EXCEL_SHEET_NAME = "Sheet1"
    # EXCEL_FILE_PATH = r"C:\Practo_data\practo_data99.xlsx"
    # EXCEL_SHEET_NAME = "Sheet1"

