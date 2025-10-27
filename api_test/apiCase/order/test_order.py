import pytest

from api.OrderAPI import sendApi
from conf.pathConfig import data_path_order
from core.ReadExcel import ExcelReader


list1 = ExcelReader(data_path_order, "order_id").read_data()


@pytest.mark.parametrize("data", list1)
def test_001(login_fixture, data):
    r = sendApi()
    response = r.order(login_fixture, data)
    assert response.json()["code"] == data[3]
    assert response.json()["message"] == data[4]
