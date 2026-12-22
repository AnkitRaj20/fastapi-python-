# Bookly Documentation

Welcome to the engineering documentation for **Bookly**, a modular FastAPI service for managing books.

This documentation is designed with two goals in mind:
1. **Clarity for newcomers** — every concept is explained from first principles with examples directly from this codebase.
2. **Production depth** — each guide includes the internals, edge cases, and architectural tradeoffs expected of senior backend engineers (event loop behavior, Pydantic v2 validation internals, ASGI execution, exception handling, and API design).

---

## Documentation Map

### Architecture & Internals
- [**Project Structure & Modular Routing**](architecture/project-structure.md) — Domain-driven layout, `APIRouter`, API versioning (`/api/v1`), and OpenAPI generation.
- [**Async, Coroutines & ASGI**](architecture/async-and-asgi.md) — `def` vs `async def`, how FastAPI schedules work on the event loop vs threadpool, and `fastapi dev` vs `fastapi run`.

### Developer Guides
- [**Getting Started**](guides/getting-started.md) — Virtual environments, dependency management, running the server, and exploring Swagger/ReDoc.
- [**Routing & Request Parsing**](guides/routing-and-requests.md) — Path parameters, query parameters, HTTP headers, and request bodies.
- [**Schemas, Pydantic v2 & Responses**](guides/schemas-and-pydantic.md) — `BaseModel`, Rust-backed validation, `ApiResponse` envelopes, and return type nuances.
- [**Error Handling & Custom Exceptions**](guides/error-handling.md) — The `AppException` hierarchy, HTTP status mapping, and registering global exception handlers.

### API Reference
- [**Books & Core API Reference**](api/books-api.md) — Endpoint specifications, request/response payloads, status codes, and `curl` examples.

