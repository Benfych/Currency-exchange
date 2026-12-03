
class BDUnavailable(Exception):
    def __init__(self):
        self.response_code = 500
        self.response_message = "База данных недоступна"

