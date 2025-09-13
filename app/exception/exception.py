class NotFoundException(Exception):
    def __init__(self, message: str = "NOT_FOUND"):
        self.message = message

class DuplicateException(Exception):
    def __init__(self, message: str = "DUPLICATE"):
        self.message = message

class InvalidException(Exception):
    def __init__(self, message: str = "INVALID"):
        self.message = message
