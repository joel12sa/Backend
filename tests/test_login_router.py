import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.conexion.connection import Base, engine, SessionLocal
from app.models.usuario import Usuario
from passlib.context import CryptContext

client = TestClient(app)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Fixture para crear la base de datos temporal para pruebas
@pytest.fixture(scope="module")
def test_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    yield db
    db.close()
    Base.metadata.drop_all(bind=engine)
# Fixture para crear un usuario de prueba
@pytest.fixture(scope="module")
def create_test_user(test_db):
    hashed_password = pwd_context.hash("123456")
    user = Usuario(username="testuser", email="test@example.com", password=hashed_password)
    test_db.add(user)
    test_db.commit()
    test_db.refresh(user)
    return user
# -----------------------
# Tests de login
# -----------------------
"""
def test_login_exitoso(create_test_user):
    response = client.post("/auth/login", json={
        "username": "testuser",
        "password": "123456"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
"""
# -----------------------
# ERROR 
# -----------------------
"""
def test_login_usuario_inexistente():
    response = client.post("/auth/login", json={
        "username": "hola",
        "password": "123456"
    })
    assert response.status_code == 400
    assert response.json()["detail"] == "Usuario o contraseña incorrectos"

"""
# -----------------------
# Contraseña incorrecta
# -----------------------
"""
def test_login_contraseña_incorrecta(create_test_user):
    response = client.post("/auth/login", json={
        "username": "testuser",
        "password": "wrongpassword"
    })
    assert response.status_code == 400
    assert response.json()["detail"] == "Usuario o contraseña incorrectos"
"""
# -----------------------
# Campos vacíos
# -----------------------

def test_login_campos_vacios():
    response = client.post("/auth/login", json={
        "username": "",
        "password": ""
    })
    assert response.status_code == 400
    assert response.json()["detail"] == "Usuario o contraseña incorrectos"
