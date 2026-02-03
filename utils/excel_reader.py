
import openpyxl

class ExcelReader:
    def __init__(self, file_path, sheet_name):
        self.workbook = openpyxl.load_workbook(file_path)
        self.sheet = self.workbook[sheet_name]

    def get_test_data(self):
        data = []
        for row in range(2, self.sheet.max_row + 1):
            ailment = self.sheet.cell(row=row, column=1).value
            name = self.sheet.cell(row=row, column=2).value
            contact = self.sheet.cell(row=row, column=3).value
            data.append((ailment, name, contact))
        return data
