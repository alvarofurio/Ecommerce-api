from fastapi.testclient import TestClient
from main import app
from app.deps.deps import requiere_admin
from app.models.usuario import User

client = TestClient(app)

# Mock para simular un usuario administrador durante la ejecución de los tests
def mock_admin():
    return User(id=1, email="admin@test.com", es_admin=True)

app.dependency_overrides[requiere_admin] = mock_admin

def test_crear_producto_exitoso():
    # Comprueba la creación de un producto válido devolviendo un HTTP 200
    payload = {"name": "Test RTX 5090", "price": 1500.0, "stock": True, "category_id": 1}
    response = client.post("/api/v1/productos/", json=payload)
    assert response.status_code == 200
    assert response.json()["name"] == "Test RTX 5090"

def test_crear_producto_faltante_nombre():
    # Fuerza un fallo de validación en Pydantic y espera un HTTP 422 Unprocessable Entity
    payload = {"price": 1500.0, "stock": True, "category_id": 1}
    response = client.post("/api/v1/productos/", json=payload)
    assert response.status_code == 422

def test_listar_productos():
    # Verifica que el endpoint público responde con una estructura de lista
    response = client.get("/api/v1/productos/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_actualizar_producto():
    # Modifica un producto existente. Acepta 200 (éxito) o 404 (si la BD de test está vacía)
    payload = {"name": "Update Test", "price": 1600.0, "stock": False, "category_id": 1}
    response = client.put("/api/v1/productos/1", json=payload)
    assert response.status_code in [200, 404]

def test_eliminar_producto():
    # Envía la orden de borrado validando los códigos de respuesta esperados
    response = client.delete("/api/v1/productos/1")
    assert response.status_code in [200, 404]