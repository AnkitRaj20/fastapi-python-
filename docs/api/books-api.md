# Books & Core API Reference

Base URL (local development): `http://127.0.0.1:8000`

---

## Core & Learning Endpoints (`src/__init__.py`)

| Method | Path | Description | Parameters |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Health / hello world check | — |
| `GET` | `/greet/{name}` | Greet user by path param | `name: str` (path) |
| `GET` | `/intro/{name}` | Intro with required query param | `name: str` (path), `age: int` (query, required) |
| `GET` | `/intro_optional/{name}` | Intro with optional query param | `name: str` (path), `age: int = 20` (query, optional) |
| `GET` | `/get-headers` | Echoes common HTTP request headers | `Accept`, `Content-Type`, `X-User-Id`, `User-Agent`, etc. |

---

## Books Endpoints (`/api/v1/books`)

All book routes are mounted via `bookRouter` with prefix `/api/v1/books` and tag `Books`.

### 1. List All Books
- **Endpoint**: `GET /api/v1/books/`
- **Success Response**:
  ```json
  {
    "success": true,
    "message": "Book found",
    "data": [
      {
        "id": 1,
        "name": "Atomic Habits",
        "author": "James Clear",
        "genre": "Self-Help",
        "publish_year": 2018,
        "price": 450
      }
    ],
    "statusCode": 200
  }
  ```

### 2. Get Book by ID
- **Endpoint**: `GET /api/v1/books/{id}`
- **Path Parameters**: `id: int`
- **Example**:
  ```bash
  curl http://127.0.0.1:8000/api/v1/books/1
  ```
- **Errors**: Raises `NotFoundException("Book not found")` (`404`) if `id` does not match any book.

### 3. Create a Book
- **Endpoint**: `POST /api/v1/books/`
- **Request Body** (`BookModel`):
  ```json
  {
    "name": "Designing Data-Intensive Applications",
    "author": "Martin Kleppmann",
    "genre": "Engineering",
    "publish_year": 2017,
    "price": 800
  }
  ```
  > `price` is optional and defaults to `200`.
- **Example**:
  ```bash
  curl -X POST http://127.0.0.1:8000/api/v1/books/ \
    -H "Content-Type: application/json" \
    -d '{"name":"DDIA","author":"Martin Kleppmann","genre":"Engineering","publish_year":2017}'
  ```
- **Response**: `ApiResponse` with `"statusCode": 201` and the created `BookModel`.

### 4. Update a Book
- **Endpoint**: `PUT /api/v1/books/{id}`
- **Path Parameters**: `id: int`
- **Request Body**: `BookModel` (full replacement of the book entry)
- **Example**:
  ```bash
  curl -X PUT http://127.0.0.1:8000/api/v1/books/1 \
    -H "Content-Type: application/json" \
    -d '{"name":"Atomic Habits","author":"James Clear","genre":"Self-Help","publish_year":2018,"price":499}'
  ```
- **Errors**: Raises `NotFoundException("Book not found")` (`404`) if `id` is not found.

### 5. Delete a Book
- **Endpoint**: `DELETE /api/v1/books/{id}`
- **Path Parameters**: `id: int`
- **Example**:
  ```bash
  curl -X DELETE http://127.0.0.1:8000/api/v1/books/1
  ```
- **Response**: `ApiResponse` with `"message": "Book deleted"` and the removed book object.
- **Errors**: Raises `NotFoundException("Book not found")` (`404`) if `id` is not found.

