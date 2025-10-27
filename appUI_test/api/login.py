from apicore.PocoApi import pocoApi


class Login(pocoApi):
    def __init__(self):
        super().__init__()
    def get_login_pwd(self, sel):
        '''使用账户密码登录'''
        self.poco_click(sel)
    def get_login_phone_text(self, sel):
        '''点击手机号文本框'''
        self.poco_click(sel)

    def get_login_phone_input(self, sel, text):
        '''输入手机号'''
        self.poco_text(sel, text)

    def get_login_pwd_text(self, sel):
        '''点击密码文本框'''
        self.poco_click(sel)

    def get_login_pwd_input(self, sel, text):
        '''输入密码'''
        self.poco_text(sel, text)

    def get_login_click(self, sel):
        '''点击登录按钮'''
        self.poco_click(sel)

    def get_login_arg(self, sel):
        '''同意协议'''
        self.poco_click(sel)