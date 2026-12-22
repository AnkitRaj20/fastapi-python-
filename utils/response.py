from typing import Any
from fastapi import status

def ApiResponse(
    message:str = "Success",
    data:Any = None,
    statusCode:int = status.HTTP_200_OK,
):
    return {
        "success": True,
        "message": message,
        "data": data,
        "statusCode": statusCode
    }