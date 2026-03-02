# FastAPI Raw SQL Sandbox

A complete C.R.U.D. backend API built from scratch to master RESTful architecture without relying on heavy ORMs (like SQLAlchemy) or Backend-as-a-Service platforms (like Supabase).

This project acts as a ledger of competence for raw database plumbing, connection pooling, and HTTP protocol management.

## Core Engineering Concepts Demonstrated:

* **Dependency Injection:** Managed raw SQLite connections using FastAPI's `Depends` and `yield` to prevent memory leaks and eliminate repetitive `connect()`/`close()` boilerplate.
* **Defensive Architecture:** Implemented `try/except` blast shields to gracefully catch database crashes (e.g., `sqlite3.IntegrityError`) and prevent server failure.
* **Proper HTTP Status Routing:** Replaced generic `200 OK` responses with accurate network codes (`400 Bad Request`, `404 Not Found`, `409 Conflict`, `500 Internal Server Error`) via FastAPI's `HTTPException`.
* **Injection Protection:** Secured all SQL executions using parameterized tuples.
* **Data Validation:** Enforced strict inbound JSON payload schemas using Pydantic models.

## Endpoints

* `POST /api/revenue` - Create a new product.
* `GET /api/revenue` - Retrieve all products.
* `GET /api/revenue/{product_name}` - Search for products (Includes 3-character guardrail and SQL `LIKE` operator).
* `PUT /api/revenue/{product_id}` - Update existing product data.
* `DELETE /api/revenue/{product_id}` - Delete a product.