class CustomExceptionA(Exception):
    def __init__(self, message: str = "Условие не выполнено"):
        self.message = message

class CustomExceptionB(Exception):
    def __init__(self, message: str = "Ресурс не найден"):
        self.message = message
