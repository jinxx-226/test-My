import pytest

from api.AddressAPI import addressApi
from conf.pathConfig import data_path_address
from core.ReadExcel import ExcelReader

ex = ExcelReader(data_path_address, "add")
list1 = ex.read_data()
print(list1)


@pytest.mark.parametrize("data", list1)
def test_001(login_fixture, data):
    r = addressApi()
    response = r.address(login_fixture, data)
    assert response.json()["code"] == data[10]
    assert response.json()["message"] == data[9]
