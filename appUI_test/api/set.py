from apicore.PocoApi import pocoApi


class Set(pocoApi):
    def __init__(self):
        super().__init__()
    def get_set_loginout(self, sel):
        '''点击退出登录'''
        self.poco_click(sel)

    def get_loginout_click(self, sel):
        '''点击确定退出按钮'''
        self.poco_click(sel)