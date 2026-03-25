"""it is a costome exception class for handling exceptions in the application"""


class CustomException(Exception):
    """it is a costome exception class for handling exceptions in the application"""

    @staticmethod
    def not_found(message: str):
        """it is a method for handling not found exceptions"""
        return {"error": "Not Found", "message": message}

    @staticmethod
    def bad_request(message: str):
        """it is a method for handling bad request exceptions"""
        return {"error": "Bad Request", "message": message}
