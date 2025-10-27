# -*- coding: utf-8 -*-
import allure
import pytest

from api.LoginAPI import loginApi
from conf.pathConfig import data_path_id
from core.ReadExcel import ExcelReader

ex = ExcelReader(data_path_id, "id")
list1 = ex.read_data()
print(list1)


@allure.feature("登录模块")
@allure.story("登录成功")
@allure.title("登录成功")
@pytest.mark.parametrize("id,pwd,msg", list1)
def test_001(id, pwd, msg):
    r = loginApi()
    response = r.login(id, pwd)
    assert response.json()["message"] == msg
    assert response.status_code == 200
