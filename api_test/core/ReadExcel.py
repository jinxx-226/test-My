import pandas as pd


class ExcelReader:
    def __init__(self, file_path, sheet_name):
        self.file_path = file_path  # Excel 文件路径
        self.sheet_name = sheet_name  # 工作表名称

    def read_data(self):
        # 使用 pandas 读取 Excel 文件
        df = pd.read_excel(self.file_path, sheet_name=self.sheet_name, engine="openpyxl")

        # 将数据逐行读取并放入多维列表中
        data_list = df.values.tolist()

        return data_list
