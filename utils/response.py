from typing import Any
from fastapi import status

def ApiResponse(
    message:str = "Success",
    data:Any = None,
    statusCode:int = status.HTTP_201_CREATED,
):
    return {
        "success": True,
        "message": message,
        "data": data,
        "statusCode": statusCode
    }