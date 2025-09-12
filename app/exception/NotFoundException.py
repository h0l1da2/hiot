class NotFoundException(Exception):
    def __init__(self, message: str):
        if message:
            self.message = message
        else:
            self.message = "NOT FOUND"
