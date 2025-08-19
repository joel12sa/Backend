from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.squemas.schemas import UsuarioCreate, UsuarioLogin, UsuarioResponse
from app.service.crud_service import crear_usuario, autenticar_usuario
from app.db.conexion.connection import get_db

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UsuarioResponse)
def register(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    db_usuario = crear_usuario(db, usuario)
    return db_usuario

@router.post("/login", response_model=UsuarioResponse)
def login(user: UsuarioLogin, db: Session = Depends(get_db)):
    usuario = autenticar_usuario(db, user.username, user.password)
    if not usuario:
        raise HTTPException(status_code=400, detail="Usuario o contraseña incorrectos")
    return usuario
