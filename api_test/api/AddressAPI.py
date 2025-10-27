import requests

from apicore.SendRequest import sendRequest
from conf.Readini import readIni

host = readIni().get_ip_port()


class addressApi(sendRequest):
    def address(self, token, *args):
        uri = '/api/front/address/edit'
        data = {
            "realName": args[0][0],
            "phone": args[0][1],
            "detail": args[0][2],
            "id": args[0][3],
            "address": {
                "province": args[0][4],
                "city": args[0][5],
                "district": args[0][6],
                "cityId": args[0][7]
            },
            "isDefault": args[0][8]
        }
        headers = {
            "Content-Type": "application/json",
            "authori-zation": token
        }
        response = self.send_request("POST", uri, header=headers, json=data)
        if response.status_code == 200:
            return response
        else:
            return None
