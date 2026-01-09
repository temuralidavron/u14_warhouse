class User:
    def __init__(self,id,username,balance):
        self.id=id
        self.username=username
        self.balance=balance

    def get_info(self):
        return f"Korxona nomi:{self.username.upper()} BAlance {self.balance}"
