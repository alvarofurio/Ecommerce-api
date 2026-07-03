from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.deps.deps import get_db
from app.schemas.usuario import UsuarioCreate, UsuarioResponse
from app.crud import crud_usuario
from app.core import security

router = APIRouter()

@router.post("/registro", response_model=UsuarioResponse)
def registrar_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    if crud_usuario.obtener_usuario_por_email(db, email=usuario.email):
        raise HTTPException(status_code=400, detail="Email ya registrado")
    return crud_usuario.crear_usuario(db, usuario)

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud_usuario.obtener_usuario_por_email(db, email=form_data.username)
    if not user or not security.verify_password(form_data.password, user.password):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    
    token = security.crear_token(data_sub=user.email, es_admin=user.es_admin)
    return {"access_token": token, "token_type": "bearer"}