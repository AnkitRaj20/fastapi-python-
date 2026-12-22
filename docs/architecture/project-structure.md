# Project Structure & Modular Routing

As a FastAPI codebase grows beyond a few endpoints, putting every route in a single file quickly becomes unmaintainable. Bookly follows a **domain-driven modular structure** so each feature owns its routes, schemas, and constants.

---

## Directory Layout

```text
src/
├── __init__.py            # Application entrypoint (FastAPI instance, root routes, router mounting)
├── books/                 # "Books" domain module
│   ├── __init__.py__
│   ├── routes.py          # APIRouter with CRUD endpoints
│   └── schemas.py         # Pydantic request/response models
├── constant/
│   └── book.py            # In-memory book dataset (temporary data store)
└── utils/
    ├── exception.py       # Domain exception hierarchy (AppException)
    └── response.py        # Standardized ApiResponse envelope
```

---

## How FastAPI Wires Everything Together

In [`src/__init__.py`](../../src/__init__.py), the application is initialized once and routers are mounted with a versioned prefix:

```python
version = "v1"

app = FastAPI(
    title="Bookly",
    description="A simple API for managing books",
    version=version,
)

app.include_router(bookRouter, prefix=f"/api/{version}/books", tags=["Books"])
```

### Why `APIRouter` Matters
`APIRouter` in [`src/books/routes.py`](../../src/books/routes.py) works like a mini `FastAPI` instance:
- **Decoupling**: `books/routes.py` defines `@bookRouter.get("/")` and `@bookRouter.get("/{id}")` without hardcoding `/api/v1/books`.
- **Single-point versioning**: Changing `version = "v2"` or mounting the router under a different prefix updates all book endpoints in one place.
- **OpenAPI grouping**: Passing `tags=["Books"]` groups all router endpoints under a collapsible **Books** section in Swagger UI (`/docs`) and ReDoc (`/redoc`).

---

## Senior Engineering Notes

1. **API Versioning Strategy**
   - Prefixing routes with `/api/v1/...` is URI-based versioning. It makes breaking changes explicit and allows `v1` and `v2` routers to coexist during migrations.
   - The `version` passed to `FastAPI(..., version=version)` controls the OpenAPI spec metadata, while the router `prefix` controls the actual URL path.

2. **Package Initializer Naming**
   - Python treats `__init__.py` as a package marker. Note that `src/books/` currently has `__init.py__` (a typo for `__init__.py`). Python 3 supports implicit namespace packages so imports still work, but standardizing on `__init__.py` avoids tooling/packaging surprises.

3. **In-Memory State vs. Persistence**
   - [`src/constant/book.py`](../../src/constant/book.py) stores `BOOKS` as a Python `list` in process memory.
   - **Tradeoff**: Great for prototyping, zero setup. In production, however, any server restart wipes mutations, and running multiple worker processes (`fastapi run --workers 4`) gives each worker its own isolated copy of `BOOKS`. The next architectural step is replacing `BOOKS` with a repository/service layer backed by a database (e.g., PostgreSQL + SQLAlchemy/SQLModel).

