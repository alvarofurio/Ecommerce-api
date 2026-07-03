# 🛒 E-Commerce RESTful API

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688.svg?logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0+-red.svg?logo=sqlalchemy&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-4479A1.svg?logo=mysql&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Passing-brightgreen.svg?logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📌 Descripción General & Motivación

Motor backend robusto y escalable diseñado para plataformas de comercio electrónico. Construido bajo los principios de **Clean Architecture**, este sistema garantiza alta cohesión y bajo acoplamiento, aislando las reglas de negocio de los detalles de infraestructura. Proporciona una solución íntegra para la gestión de identidad, catálogo de productos, persistencia de carritos de compra y procesamiento transaccional de pedidos.

## 🚀 Características Principales

*   **Autenticación y Autorización (RBAC):** Flujo de tokens asimétricos JWT (*stateless*) y control de acceso basado en roles (Administrador/Usuario). Hasheo criptográfico mediante algoritmo iterativo `Bcrypt`.
*   **Gestión de Catálogo Protegida:** Operaciones CRUD sobre productos y categorías restringidas perimetralmente mediante inyección de dependencias a usuarios administradores.
*   **Carrito de Compras Persistente:** Mantenimiento transaccional del estado de compra en base de datos. Soporta acumulación de stock y eliminación granular (Time Complexity $O(1)$ en búsquedas indexadas por Foreign Key).
*   **Checkout Atómico (ACID):** Conversión de carrito a pedido consolidado con cálculo matemático de importes en tiempo de ejecución. 
*   **Concurrencia Segura:** Implementación de bloqueo pesimista (*Pessimistic Locking*) a nivel de fila en InnoDB para evitar condiciones de carrera durante actualizaciones de inventario críticas.

---

## 🏗️ Arquitectura e Informe Técnico

El diseño del sistema se fundamenta en un patrón multicapa orientado a microservicios monolíticos, diseñado para maximizar la mantenibilidad del código y la inyección de dependencias (DI).

> **💡 Nota Arquitectónica:** FastAPI orquesta el ciclo de vida del *request*, inyectando dinámicamente conexiones de base de datos seguras por subproceso (Thread-safe) que se liberan automáticamente, previniendo fugas de memoria.

### Estructura de Capas

| Capa | Directorio | Descripción Técnica |
| :--- | :--- | :--- |
| **Dominio** | `models/` | Entidades de BD mapeadas vía SQLAlchemy (ORM). Totalmente agnósticas al contexto HTTP. |
| **Validación (DTOs)** | `schemas/` | Contratos I/O definidos mediante Pydantic para deserialización estricta. |
| **Acceso a Datos** | `crud/` | Patrón *Repository*. Encapsulación de consultas SQL y lógicas transaccionales. |
| **Transporte** | `api/v1/` | Enrutamiento HTTP de FastAPI. Interceptan peticiones y resuelven *status codes*. |
| **Transversal** | `core/`, `deps/` | Inyección de dependencias, criptografía, autenticación y gestión de entorno. |
| **Infraestructura** | `db/` | Configuración del *Engine* ASGI y el manejador de sesiones. |

### Diagrama de Modelado Lógico (ER)

```text
+-------------------+       +-------------------+       +-------------------+
|       USERS       | 1   1 |      CARRITOS     | 1   N |   ITEMS_CARRITO   |
|-------------------|-------|-------------------|-------|-------------------|
| PK  id            |       | PK  id            |       | PK  id            |
|     nombre        |       | FK  usuario_id    |       | FK  carrito_id    |
|     email (UQ)    |       +-------------------+       | FK  producto_id   |
|     password      |                                   |     cantidad      |
|     es_admin      |                                   +-------------------+
+-------------------+                                             | N
          | 1                                                     |
          |                                                       | 1
          | N                                           +-------------------+
+-------------------+       +-------------------+       |      PRODUCTS     |
|     PEDIDOS       | 1   N | DETALLES_PEDIDO   | N   1 |-------------------|
|-------------------|-------|-------------------|-------| PK  id            |
| FK  usuario_id    |       | PK  id            |       |     name          |
|     fecha         |       | FK  pedido_id     |       |     price         |
|     total         |       | FK  producto_id   |       |     stock         |
+-------------------+       |     cantidad      |       | FK  category_id   |
                            |     subtotal      |       +-------------------+
                            +-------------------+



## 🛠️ Stack Tecnológico & Dependencias

| Tecnología | Rol en el Sistema |
| :--- | :--- |
| **FastAPI** | Framework asíncrono para enrutamiento y serialización. |
| **SQLAlchemy 2.0** | ORM principal para la persistencia relacional. |
| **Pydantic (Settings)** | Validación de esquemas y gestión determinista del `.env`. |
| **PyMySQL** | Driver conector de base de datos MySQL. |
| **Passlib & python-jose** | Criptografía adaptativa y firma de tokens JWT. |
| **Pytest & HTTPX** | Suite de QA automatizada para aserciones de integración. |


## 💻 Instalación y Configuración

**1. Clonar el repositorio**
```bash
git clone [https://github.com/tu-usuario/ecommerce-api.git](https://github.com/tu-usuario/ecommerce-api.git)
cd ecommerce-api
```

**2. Crear y activar el entorno virtual**
```bash
python -m venv venv
# En Windows:
venv\Scripts\activate
# En Linux/macOS:
source venv/bin/activate
```

**3. Instalar dependencias**
```bash
pip install -r requirements.txt
```

**4. Configuración del Entorno (.env)**
Crea un archivo *.env* en el directorio raíz. Utiliza este esquema:
```bash
SECRET_KEY=tu_clave_super_secreta_aqui_generada_criptograficamente
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=mysql+pymysql://usuario:password@localhost:3306/ecommerce_db
```

**5. Inicialización y Ejecución**
La base de datos y las tablas se generan dinámicamente mediante el evento de ciclo de vida (*lifespan*) al arrancar.

```bash
uvicorn main:app --reload
```

La documentación interactiva de Swagger UI estará disponible en *http://127.0.0.1:8000/docs*