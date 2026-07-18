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

> **This project implements the backend of a small e-commerce platform using FastAPI and SQLAlchemy. It provides the complete purchase flow, including user authentication, product and category management, persistent shopping carts and order creation. The API also handles stock updates atomically during checkout to ensure data consistency under concurrent requests. The codebase is organized following a layered architecture, separating HTTP routing, business logic and database access to keep each component focused on a single responsibility.**

## ✨ Highlights

- Layered architecture separating routing, business logic and persistence.
- JWT-based authentication with Role-Based Access Control (RBAC).
- Secure password hashing using the `Bcrypt` algorithm.
- Persistent shopping cart with transactional consistency.
- Interactive API documentation with Swagger UI.
- Automated integration testing with Pytest and HTTPX.

## 🚀 Features

- **JWT Authentication & Role-Based Authorization:** Users authenticate using JWT bearer tokens. Administrator accounts can manage products and categories, while customers can browse the catalog, manage their shopping cart and place orders.
- **Product & Category Management:** CRUD operations for products and categories. Administrative endpoints are protected through FastAPI dependency injection, preventing unauthorized access before reaching the database layer.
- **Persistent Shopping Cart:** Transactional cart persistence with support for quantity accumulation and granular item remova
- **Concurrency-Safe Inventory:** Stock updates are protected using InnoDB row-level pessimistic locking (`SELECT ... FOR UPDATE`), preventing multiple concurrent purchases from reserving the same inventory.

---

## 🏗️ Architecture

The project follows a **layered architecture inspired by Clean Architecture**, separating HTTP handling, validation, persistence and infrastructure concerns into independent modules.
### Request Lifecycle

Every incoming request follows the same execution flow:

```text
                 HTTP Request
                      │
                      ▼
        ┌─────────────────────────┐
        │        api/v1/          │
        │  Endpoints & Validation │
        └──────────┬──────────────┘
                   │
                   ▼
        ┌─────────────────────────┐
        │       deps/, core/      │
        │ Auth • Permissions • DB │
        └──────────┬──────────────┘
                   │
                   ▼
        ┌─────────────────────────┐
        │        crud/            │
        │ Business Operations     │
        └──────────┬──────────────┘
                   │
                   ▼
        ┌─────────────────────────┐
        │      models/            │
        │     SQLAlchemy ORM      │
        └──────────┬──────────────┘
                   │
                   ▼
        ┌─────────────────────────┐
        │        MySQL            │
        └─────────────────────────┘
```

### Layer Structure

| Layer | Directory | Responsibility |
| :--- | :--- | :--- |
| **API** | `api/v1/` | Defines HTTP endpoints, validates incoming requests and returns HTTP responses. Business logic is delegated to lower layers. |
| **Validation** | `schemas/` | Pydantic models used to validate request/response bodies and serialize API responses. |
| **CRUD** | `crud/` | Encapsulates all business and database operations using SQLAlchemy. |
| **Models** | `models/` | SQLAlchemy ORM models representing the application's relational database schema. |
| **Dependencies** | `deps/` | Shared FastAPI dependencies, including authentication, authorization and database session injection. |
| **Core** | `core/` | Security utilities, JWT handling, password hashing and application configuration. |
| **Database** | `db/` | Database engine initialization and SQLAlchemy session management. |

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
