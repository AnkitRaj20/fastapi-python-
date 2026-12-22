# Error Handling & Custom Exceptions

Clean error handling separates business-logic failures (e.g., "book not found") from unexpected crashes. Bookly defines a custom exception hierarchy in [`src/utils/exception.py`](../../src/utils/exception.py).

---

## 1. The `AppException` Hierarchy

```python
class AppException(Exception):
    def __init__(self, message: str, statusCode: int = status.HTTP_400_BAD_REQUEST):
        self.message = message
        self.status_code = statusCode
        super().__init__(message)
```

Specialized subclasses map directly to standard HTTP error semantics:

| Exception Class | HTTP Status | Intended Use |
| :--- | :--- | :--- |
| `BadRequestException` | `400 Bad Request` | Invalid business input or malformed state |
| `UnAuthorizedException` | `401 Unauthorized` | Missing or invalid authentication credentials |
| `ForbiddenException` | `403 Forbidden` | Authenticated user lacks permission |
| `NotFoundException` | `404 Not Found` | Requested resource (e.g., book ID) does not exist |
| `ServerException` | `500 Internal Server Error` | Unexpected server/downstream failure |

> **Bug Note**: In [`src/utils/exception.py`](../../src/utils/exception.py), `ForbiddenException` is currently declared as `class ForbiddenException():` without inheriting from `AppException`. It should inherit from `AppException` (`class ForbiddenException(AppException):`) so `super().__init__(...)` works and global handlers can catch it uniformly.

---

## 2. How FastAPI Handles Custom Exceptions (Critical Detail)

In [`src/books/routes.py`](../../src/books/routes.py), routes raise `NotFoundException("Book not found")`.

**Important**: FastAPI only turns `fastapi.HTTPException` into a JSON error response automatically. For any **custom Python exception** like `AppException`, if no exception handler is registered on `app`, Starlette/FastAPI treats it as an unhandled error and returns **`500 Internal Server Error`** instead of `404`.

### Production Pattern: Global Exception Handler
To make `AppException` subclasses return structured JSON with their `status_code`, register a handler once in [`src/__init__.py`](../../src/__init__.py):

```python
from fastapi import Request
from fastapi.responses import JSONResponse
from src.utils.exception import AppException

@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.message,
            "data": None,
            "statusCode": exc.status_code,
        },
    )
```

### Why Custom Exceptions Beat Scattering `HTTPException`
- **Decoupling**: Your service/domain layer can raise `NotFoundException` without importing FastAPI's HTTP layer everywhere.
- **Consistency**: Every error response automatically shares the same `{success, message, data, statusCode}` shape as `ApiResponse`.
- **Observability**: A single global handler is the ideal place to attach structured logging, request IDs, or error-tracking (e.g., Sentry) for `5xx` errors while keeping `4xx` responses clean.

