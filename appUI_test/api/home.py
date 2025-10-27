from apicore.PocoApi import pocoApi


class Home(pocoApi):
    def __init__(self):
        super().__init__()

    def skip_ad(self):
        '''跳过广告'''
        self.poco_skip_ad()

    def get_my(self, text):
        '''dock栏'''
        self.poco_click(text=text)

