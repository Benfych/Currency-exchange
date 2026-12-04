
class BDUnavailable(Exception):
    def __init__(self):
        self.response_code = 500
        self.response_message = "База данных недоступна"

    def get_error_data(self):
        return [(self.response_code, self.response_message)]
