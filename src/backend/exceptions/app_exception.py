class AppException(Exception):
    def __init__(self, response_code, response_message):
        self.response_code = response_code
        self.response_message = response_message

    def get_error_data(self):
        return [(self.response_code, self.response_message)]