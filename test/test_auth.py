from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_ping_docs():
    # Verifica que el servidor está levantado y Swagger UI es accesible (HTTP 200)
    response = client.get("/docs")
    assert response.status_code == 200

def test_login_invalido():
    # Valida que el sistema rechaza credenciales inexistentes con un 401 Unauthorized
    response = client.post(
        "/api/v1/auth/login", 
        data={"username": "falso@email.com", "password": "wrongpassword"}
    )
    assert response.status_code == 401
    assert response.json()["detail"] == "Credenciales incorrectas"