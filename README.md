<div align="center">

# 🛒 E-Commerce RESTful API

**A RESTful e-commerce backend built with FastAPI, SQLAlchemy and MySQL, featuring JWT authentication, persistent shopping carts and transactional order processing.**

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-Authentication-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Passing-brightgreen?style=for-the-badge&logo=pytest&logoColor=white)

</div>

> **A scalable RESTful API for e-commerce applications featuring JWT authentication, role-based access control (RBAC), persistent shopping carts, atomic checkout, and concurrency-safe inventory management. Built following Clean Architecture principles to maximize maintainability, modularity, and testability.**

## ✨ Highlights

- Layered architecture separating routing, business logic and persistence.
- JWT-based authentication with Role-Based Access Control (RBAC).
- Secure password hashing using the `Bcrypt` algorithm.
- Persistent shopping cart with transactional consistency.
- Interactive API documentation with Swagger UI.
- Automated integration testing with Pytest and HTTPX.

---

## 📖 Overview

This project implements the backend of a small e-commerce platform using FastAPI and SQLAlchemy.

It provides the complete purchase flow, including user authentication, product and category management, persistent shopping carts and order creation. The API also handles stock updates atomically during checkout to ensure data consistency under concurrent requests.

The codebase is organized following a layered architecture, separating HTTP routing, business logic and database access to keep each component focused on a single responsibility.

---

## 🚀 Features

- **Authentication & Authorization (RBAC):** Stateless JWT authentication with role-based access control for administrators and customers. Passwords are securely hashed using the iterative `Bcrypt` algorithm.
- **Protected Catalog Management:** CRUD operations for products and categories restricted to administrator accounts through FastAPI dependency injection.
- **Persistent Shopping Cart:** Transactional cart persistence with support for quantity accumulation and granular item removal (constant-time lookups using indexed foreign keys).
- **Atomic Checkout (ACID):** Converts shopping carts into consolidated orders while calculating totals dynamically within a single transaction.
- **Concurrency Safety:** Uses row-level **Pessimistic Locking** in InnoDB to prevent race conditions during critical inventory updates.

---

## 🏗️ Architecture

The project follows a layered architecture inspired by **Clean Architecture**, designed to maximize maintainability, testability, and dependency injection (DI).

> **💡 Architectural Note:** Every request receives its own SQLAlchemy session through FastAPI's dependency injection system. The session is automatically committed or rolled back and released once the request finishes.

### Layer Structure

| Layer | Directory | Technical Description |
| :--- | :--- | :--- |
| **Domain** | `models/` | Database entities mapped through SQLAlchemy ORM, independent of the HTTP layer. |
| **Validation (DTOs)** | `schemas/` | Pydantic models defining request and response contracts with strict validation. |
| **Data Access** | `crud/` | Repository layer encapsulating SQL queries and transactional business logic. |
| **Transport** | `api/v1/` | FastAPI routing layer responsible for request handling and HTTP responses. |
| **Cross-Cutting** | `core/`, `deps/` | Dependency injection, authentication, cryptography, and environment configuration. |
| **Infrastructure** | `db/` | Database engine configuration and session management. |
## 🏗️ Architecture

The project follows a **layered architecture inspired by Clean Architecture**, separating HTTP handling, validation, persistence and infrastructure concerns into independent modules. Each layer has a single responsibility, making the codebase easier to understand, test and extend.

### Request Lifecycle

Every incoming request follows the same execution flow:

```text
HTTP Request
      │
      ▼
api/v1/
(FastAPI endpoints)
      │
      ▼
deps/
(Authentication & DB session)
      │
      ▼
crud/
(Database operations)
      │
      ▼
models/
(SQLAlchemy ORM)
      │
      ▼
MySQL
```

FastAPI injects a dedicated SQLAlchemy session into each request through dependency injection. The session is automatically released once the request finishes, ensuring proper resource management without exposing database lifecycle logic to the routing layer.

### Layer Structure

| Layer | Directory | Responsibility |
| :--- | :--- | :--- |
| **API** | `api/v1/` | Defines HTTP endpoints, validates incoming requests and returns HTTP responses. Business logic is delegated to lower layers. |
| **Schemas** | `schemas/` | Pydantic models used to validate request bodies and serialize API responses. |
| **CRUD** | `crud/` | Encapsulates all database operations using SQLAlchemy, keeping queries separate from the routing layer. |
| **Models** | `models/` | SQLAlchemy ORM models representing the application's relational database schema. |
| **Dependencies** | `deps/` | Shared FastAPI dependencies, including authentication, authorization and database session injection. |
| **Core** | `core/` | Security utilities, JWT handling, password hashing and application configuration. |
| **Database** | `db/` | Database engine initialization and SQLAlchemy session management. |

This separation keeps HTTP concerns independent from persistence, allowing each layer to evolve without affecting the others.

### Entity Relationship Diagram

```text
+-------------------+       +-------------------+       +-------------------+
|       USERS       | 1   1 |      CARTS        | 1   N |    CART_ITEMS     |
|-------------------|-------|-------------------|-------|-------------------|
| PK  id            |       | PK  id            |       | PK  id            |
|     name          |       | FK  user_id       |       | FK  cart_id       |
|     email (UQ)    |       +-------------------+       | FK  product_id    |
|     password      |                                   |     quantity      |
|     is_admin      |                                   +-------------------+
+-------------------+                                             | N
          | 1                                                     |
          |                                                       | 1
          | N                                           +-------------------+
+-------------------+       +-------------------+       |      PRODUCTS     |
|      ORDERS       | 1   N |   ORDER_DETAILS   | N   1 |-------------------|
|-------------------|-------|-------------------|-------| PK  id            |
| FK  user_id       |       | PK  id            |       |     name          |
|     date          |       | FK  order_id      |       |     price         |
|     total         |       | FK  product_id    |       |     stock         |
+-------------------+       |     quantity      |       | FK  category_id   |
                            |     subtotal      |       +-------------------+
                            +-------------------+
```

## 🛠️ Technology Stack

| Technology | Role |
| :--- | :--- |
| **FastAPI** | Asynchronous web framework for routing, dependency injection, and serialization. |
| **SQLAlchemy 2.0** | ORM for relational database persistence. |
| **Pydantic (Settings)** | Data validation and deterministic environment configuration. |
| **PyMySQL** | MySQL database driver. |
| **Passlib & python-jose** | Password hashing and JWT token generation. |
| **Pytest & HTTPX** | Automated integration testing framework. |


## 💻 Installation & Configuration

**1. Clone the repository**
```bash
git clone https://github.com/alvarofurio/Fastapi-ecommerce-api.git
cd Fastapi-ecommerce-api
```

**2. Create and activate the virtual environment**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate
```

**3. Install the dependencies**
```bash
pip install -r requirements.txt
```

**4. Environment Configuration (.env)**

Create a *.env* file in the project's root directory using the following template:

```bash
SECRET_KEY=your_cryptographically_generated_super_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/ecommerce_db
```

**5. Initialization & Execution**

The database and its tables are created dynamically during application startup through the FastAPI *lifespan* event.

```bash
uvicorn main:app --reload
```

The interactive Swagger UI documentation will be available at *http://127.0.0.1:8000/docs*
