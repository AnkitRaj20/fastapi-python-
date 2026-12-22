from fastapi import status

class AppException(Exception):
    def __init__(self, message:str, statusCode:int=status.HTTP_400_BAD_REQUEST):
        self.message=message
        self.status_code=statusCode
        
        super().__init__(message)  

class BadRequestException(AppException):
    def __init__(self, message:str = "Bad Request"):
        super().__init__(message, status.HTTP_400_BAD_REQUEST)

class UnAuthorizedException(AppException):
    def __init__(self, message:str = "Unauthorized"):
        super().__init__(message, status.HTTP_401_UNAUTHORIZED)

class ForbiddenException():
    def __init__(self, message:str = "Forbidden"):
        super().__init__(message, status.HTTP_403_FORBIDDEN)

class NotFoundException(AppException):
    def __init__(self, message:str = "Not Found"):
        super().__init__(message, status.HTTP_404_NOT_FOUND)

class ServerException(AppException):
    def __init__(self, message:str = "Internal Server Error"):
        super().__init__(message, status.HTTP_500_INTERNAL_SERVER_ERROR)