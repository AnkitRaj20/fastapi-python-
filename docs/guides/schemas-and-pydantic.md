# Schemas, Pydantic v2 & Responses

Bookly uses **Pydantic v2** (`pydantic==2.14.4`, powered by Rust-backed `pydantic_core`) for request validation and serialization, alongside a custom `ApiResponse` envelope for consistent API responses.

---

## 1. Request Schemas (`BookModel`)

Defined in [`src/books/schemas.py`](../../src/books/schemas.py):

```python
from typing import Optional
from pydantic import BaseModel

class BookModel(BaseModel):
    name: str
    author: str
    genre: str
    publish_year: int
    price: Optional[float] = 200
```

### What Pydantic Gives You Out of the Box
- **Type validation & coercion**: `publish_year: "2018"` is coerced to `2018`; `"not-a-year"` fails fast with a `422` error detailing the exact field path and reason.
- **Defaults**: Omitting `price` in JSON defaults it to `200`.
- **OpenAPI schema generation**: `BookModel` automatically populates the Request Body schema and example values in `/docs`.

### Senior Engineering Notes on Schemas
1. **Separate Input vs. Output Schemas**: In production APIs, create-payloads (`BookCreate`), update-payloads (`BookUpdate`, where fields are optional for `PATCH`), and database/response models (`BookOut` with `id: int`) are usually separate classes. That way, clients cannot forge server-generated fields like `id` or `created_at` on `POST`.
2. **Domain Constraints with `Field`**: As validation rules grow, use `pydantic.Field` to enforce invariants at the boundary (e.g., `price: float = Field(default=200, gt=0)`, `publish_year: int = Field(ge=1450, le=2100)`).

---

## 2. Standardized Response Envelope (`ApiResponse`)

Defined in [`src/utils/response.py`](../../src/utils/response.py):

```python
def ApiResponse(
    message: str = "Success",
    data: Any = None,
    statusCode: int = status.HTTP_200_OK,
):
    return {
        "success": True,
        "message": message,
        "data": data,
        "statusCode": statusCode,
    }
```

Wrapping responses in a consistent `{success, message, data, statusCode}` envelope makes frontend/mobile clients simpler because every endpoint shares the same top-level shape.

---

## 3. Two Subtle FastAPI Behaviors to Watch Out For

1. **HTTP Status Code vs. JSON `statusCode` Field**
   - In `create_book`, `ApiResponse("Book created", book, status.HTTP_201_CREATED)` sets `"statusCode": 201` inside the JSON body, but FastAPI's actual HTTP response status defaults to `200 OK` unless you set `status_code=status.HTTP_201_CREATED` on the route decorator (`@bookRouter.post("/", status_code=status.HTTP_201_CREATED)`) or return a `JSONResponse`.
   - **Rule of thumb**: Always keep the HTTP transport status code and the JSON envelope `statusCode` in sync—HTTP clients, CDNs, and monitoring tools inspect the HTTP status line, not your JSON body.

2. **Return Type Annotation vs. Actual Return Value**
   - In [`src/books/routes.py`](../../src/books/routes.py), `get_book_by_id` is annotated `-> BookModel` while returning `ApiResponse("Book found", book)` (a `dict` with `{success, message, data, statusCode}`).
   - In FastAPI, a route's `-> ReturnType` annotation acts like `response_model` and validates/filters the returned data against that type. When returning an `ApiResponse` envelope, annotate `-> dict` (or a generic `ApiResponseSchema[BookModel]`) so FastAPI's response validation and OpenAPI docs match the actual payload.

