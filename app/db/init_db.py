from app.db.database import engine, Base
# Importar todos los modelos para que SQLAlchemy los reconozca
from app.models import usuario, categoria, producto
from app.models import usuario, categoria, producto, pedido

def init_db():
    Base.metadata.create_all(bind=engine)