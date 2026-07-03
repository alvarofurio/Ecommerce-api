from pydantic import BaseModel

class ProductoBase(BaseModel):
    name: str
    price: float
    stock: bool = True
    category_id: int

class ProductoCreate(ProductoBase):
    pass

class ProductoResponse(ProductoBase):
    id: int

    class Config:
        from_attributes = True