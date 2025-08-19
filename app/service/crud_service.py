from sqlalchemy.orm import Session
from app.models.usuario import Usuario
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def crear_usuario(db: Session, usuario):
    hashed_password = pwd_context.hash(usuario.password)
    db_usuario = Usuario(
        username=usuario.username,
        email=usuario.email,
        password=hashed_password
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario

def autenticar_usuario(db: Session, username: str, password: str):
    usuario = db.query(Usuario).filter(Usuario.username == username).first()
    if not usuario:
        return False
    if not pwd_context.verify(password, usuario.password):
        return False
    return usuario
