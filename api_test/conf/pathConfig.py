import os

# 项目地址
base_path = os.path.split(os.path.dirname(__file__))[0]

# 配置文件
config_path = base_path + r'\conf\config.ini'

# 数据目录
data_path = base_path + r'\datas'
# 收货地址
data_path_address = data_path + r'\add.xlsx'
# 账户密码
data_path_id = data_path + r'\id.xlsx'
# 订单
data_path_order = data_path + r'\order.xlsx'
# token
data_path_token = data_path + r'\token.xlsx'

if __name__ == '__main__':
    print(base_path)
    print(config_path)