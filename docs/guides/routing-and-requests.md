# Routing & Request Parsing

FastAPI inspects Python type hints and parameter defaults to automatically extract, validate, and convert incoming HTTP data from **path parameters**, **query parameters**, **headers**, and **JSON request bodies**.

---

## 1. Path Parameters

Path parameters capture dynamic segments of the URL:

```python
@app.get("/greet/{name}")
async def greet_user(name: str) -> dict:
    return {"message": f"Hello {name}"}
```

When a type annotation like `id: int` is used (as in `GET /api/v1/books/{id}`), FastAPI:
1. Parses the string segment from the URL.
2. Coerces it to `int` (so `"42"` becomes `42`).
3. Automatically returns **`422 Unprocessable Entity`** with a structured validation error if the client sends `/api/v1/books/abc`.

---

## 2. Query Parameters (Required vs. Optional)

Function parameters that do **not** appear in the URL path are automatically treated as **query parameters**:

```python
# Required query parameter: /intro/Ankit?age=25
@app.get("/intro/{name}")
async def intro(name: str, age: int) -> dict:
    return {"message": f"Hello my name is {name} and my age is {age}"}

# Optional query parameter with default: /intro_optional/Ankit (age defaults to 20)
@app.get("/intro_optional/{name}")
async def intro_optional(name: str, age: Optional[int] = 20) -> dict:
    return {"message": f"Hello my name is {name} and my age is {age}"}
```

- **No default value** (`age: int`) -> **Required** query parameter. Omitting `?age=` triggers a `422` validation error.
- **Default value** (`age: Optional[int] = 20`) -> **Optional** query parameter.

---

## 3. HTTP Headers

To read HTTP request headers instead of query parameters, declare the parameter with `Header(...)`:

```python
@app.get("/get-headers")
async def get_header(
    accept: str = Header(None),
    content_type: str = Header(None),
    x_user_id: Optional[str] = Header(None),
    user_agent: str = Header(None),
    ...
):
```

### Automatic Underscore-to-Hyphen Conversion
HTTP headers conventionally use hyphens (e.g., `X-User-Id`, `Content-Type`), which are invalid in Python variable names. By default, `Header()` converts underscores `_` to hyphens `-` and matches headers **case-insensitively**:
- `x_user_id` matches `X-User-Id` or `x-user-id`.
- `content_type` matches `Content-Type`.

> **Senior Tip**: If you ever need to read a header that literally contains an underscore (e.g., `my_header`), pass `Header(None, convert_underscores=False)`. Also, for modern FastAPI (0.95+), `Annotated[Optional[str], Header()] = None` is preferred over `= Header(None)` because it keeps type checkers and reusable dependencies cleaner.

---

## 4. Request Body (JSON)

When a parameter's type is a Pydantic `BaseModel` (like `book: BookModel` in `POST /api/v1/books/`), FastAPI reads the HTTP request body as JSON, validates every field against `BookModel`, and injects the parsed model instance into your handler.

### Parameter Resolution Summary
FastAPI resolves each handler parameter using this precedence:
1. Matches a `{param}` in the route path -> **Path parameter**
2. Annotated with `Header(...)`, `Cookie(...)`, `Query(...)`, etc. -> **Explicit source**
3. Type is a Pydantic `BaseModel` -> **Request body**
4. Singular type (`str`, `int`, `float`, `bool`) -> **Query parameter**

