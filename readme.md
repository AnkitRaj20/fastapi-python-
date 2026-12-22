# Bookly — FastAPI REST Service

A modular REST API for managing books, built with **FastAPI**, **Pydantic v2**, and **Starlette** to demonstrate clean backend architecture, request validation, standardized responses, and async-first design.

---

## Tech Stack

- **Framework**: FastAPI `0.168.4`
- **ASGI Toolkit**: Starlette `1.11.2` + AnyIO `4.16.0`
- **Validation**: Pydantic `2.14.4` (`pydantic_core` `2.50.5`)
- **Language**: Python 3.10+

---

## Quick Start

```bash
# 1. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start development server (auto-reload)
fastapi dev src/__init__.py

# Or start in production mode
fastapi run src/__init__.py
```

Once running, open the interactive API documentation:
- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

---

## Project Structure

```text
.
├── docs/
│   ├── README.md                          # Documentation index
│   ├── architecture/
│   │   ├── async-and-asgi.md              # Event loop, coroutines, def vs async def
│   │   └── project-structure.md           # Modular APIRouter layout & versioning
│   ├── guides/
│   │   ├── getting-started.md             # Environment & server setup
│   │   ├── routing-and-requests.md        # Path, query, headers & body parsing
│   │   ├── schemas-and-pydantic.md        # Pydantic v2 models & ApiResponse envelope
│   │   └── error-handling.md              # Custom AppException hierarchy & handlers
│   └── api/
│       └── books-api.md                   # Endpoint reference & curl examples
├── src/
│   ├── __init__.py                        # FastAPI app instance & router mounting
│   ├── books/
│   │   ├── routes.py                      # CRUD endpoints (/api/v1/books)
│   │   └── schemas.py                     # BookModel Pydantic schema
│   ├── constant/
│   │   └── book.py                        # In-memory book dataset
│   └── utils/
│       ├── exception.py                   # Custom exception hierarchy
│       └── response.py                    # Standardized ApiResponse helper
├── requirements.txt
└── readme.md
```

---

## API Overview

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Root health / hello world |
| `GET` | `/greet/{name}` | Path parameter example |
| `GET` | `/intro/{name}?age=...` | Path + required query parameter |
| `GET` | `/intro_optional/{name}` | Path + optional query parameter |
| `GET` | `/get-headers` | Inspect incoming HTTP headers |
| `GET` | `/api/v1/books/` | List all books |
| `GET` | `/api/v1/books/{id}` | Retrieve a book by ID |
| `POST` | `/api/v1/books/` | Create a new book |
| `PUT` | `/api/v1/books/{id}` | Update an existing book |
| `DELETE` | `/api/v1/books/{id}` | Delete a book |

---

## Documentation

For detailed explanations covering both fundamentals and production-level internals, start at [**`docs/README.md`**](docs/README.md):

- **Architecture**: [Project Structure](docs/architecture/project-structure.md) · [Async & ASGI](docs/architecture/async-and-asgi.md)
- **Guides**: [Getting Started](docs/guides/getting-started.md) · [Routing & Requests](docs/guides/routing-and-requests.md) · [Schemas & Pydantic](docs/guides/schemas-and-pydantic.md) · [Error Handling](docs/guides/error-handling.md)
- **API Reference**: [Books & Core API](docs/api/books-api.md)

---

## Quick Reference Notes

```bash
<!-- Install fastapi -->
pip install fastapi
pip install "fastapi[standard]"
```

```text
# Coroutine -> a function that can pause its execution and resume it later

# - A normal function defined using def is a function.
# - An asynchronous function defined using async def is a coroutine function.
# - When you call an asynchronous function, it returns a coroutine object.
# - When that coroutine is executed by an event loop, it can perform asynchronous operations.
```
