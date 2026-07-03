from sqlalchemy.orm import Session
from app.models.usuario import User
from app.schemas.usuario import UsuarioCreate
from app.core.security import hash_password

def obtener_usuario_por_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def crear_usuario(db: Session, usuario: UsuarioCreate):
    hashed_pwd = hash_password(usuario.password)
    db_user = User(
        nombre=usuario.nombre, 
        email=usuario.email, 
        password=hashed_pwd, 
        es_admin=usuario.es_admin
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user