<div align="center">

# 🛒 E-Commerce RESTful API

**A production-ready backend for modern e-commerce platforms, built with Clean Architecture, FastAPI, and SQLAlchemy.**

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-Authentication-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Passing-brightgreen?style=for-the-badge&logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

> **A scalable RESTful API for e-commerce applications featuring JWT authentication, role-based access control (RBAC), persistent shopping carts, atomic checkout, and concurrency-safe inventory management. Built following Clean Architecture principles to maximize maintainability, modularity, and testability.**

## ✨ Highlights

- Clean Architecture with clear separation of concerns.
- JWT-based authentication with Role-Based Access Control (RBAC).
- Secure password hashing using the `Bcrypt` algorithm.
- Persistent shopping cart with transactional consistency.
- Interactive API documentation with Swagger UI.
- Automated integration testing with Pytest and HTTPX.

---

## 📖 Overview

This project is a robust and scalable backend engine designed for modern e-commerce platforms. Following the principles of **Clean Architecture**, it separates business logic from infrastructure concerns, resulting in a highly maintainable, modular, and testable codebase.

The API provides a complete solution for user authentication, product catalog management, persistent shopping carts, and transactional order processing while ensuring data integrity and safe concurrent operations.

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

> **💡 Architectural Note:** FastAPI orchestrates the request lifecycle, injecting thread-safe database sessions that are automatically released after each request, preventing resource leaks.

### Layer Structure

| Layer | Directory | Technical Description |
| :--- | :--- | :--- |
| **Domain** | `models/` | Database entities mapped through SQLAlchemy ORM, independent of the HTTP layer. |
| **Validation (DTOs)** | `schemas/` | Pydantic models defining request and response contracts with strict validation. |
| **Data Access** | `crud/` | Repository layer encapsulating SQL queries and transactional business logic. |
| **Transport** | `api/v1/` | FastAPI routing layer responsible for request handling and HTTP responses. |
| **Cross-Cutting** | `core/`, `deps/` | Dependency injection, authentication, cryptography, and environment configuration. |
| **Infrastructure** | `db/` | Database engine configuration and session management. |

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