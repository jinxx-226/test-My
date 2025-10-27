import apicore.PocoApi

from apicore.PocoApi import pocoApi


class Start(pocoApi):
    def __init__(self):
        super().__init__()

    def start_go(self, app_name):
        '''启动软件'''
        self.poco_click(app_name)

    def skip_ad(self):
        self.poco_skip_ad()

    def start_home(self):
        '''HOME键'''
        self.poco_home()

if __name__ == '__main__':
    s = Start()
    s.start_go("库课网校2")
    s.skip_ad()
    s.start_home()