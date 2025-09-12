class not_found_exception(Exception):
    def __init__(self, message: str = "NOT_FOUND"):
        self.message = message
        super().__init__(self.message)