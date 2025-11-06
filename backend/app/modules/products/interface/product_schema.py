from pydantic import BaseModel, Field
from typing import Optional, List

class RegistrarProducto(BaseModel):
    code: str = Field(..., description="Código único del producto")
    title: str = Field(..., description="Título del producto")
    subtitle: Optional[str] = Field(None, description="Subtítulo o variante del producto")
    description: Optional[str] = Field(None, description="Descripción detallada del producto")
    
    brand: Optional[str] = Field(None, description="Marca del producto")
    model: Optional[str] = Field(None, description="Modelo del producto")
    year: Optional[str] = Field(None, description="Año de fabricación")
    category: Optional[str] = Field(None, description="Categoría o tipo del producto")
    price_usd: Optional[float] = Field(None, description="Precio en dólares")
    location: Optional[str] = Field(None, description="Ubicación del producto")
    modality: Optional[str] = Field(None, description="Modalidad: nuevo, usado, etc.")

    thumbnail: Optional[str] = Field(None, description="URL de imagen principal")
    images: Optional[List[str]] = Field(None, description="Lista de URLs de imágenes")
    link: Optional[str] = Field(None, description="Enlace al producto o ficha")

    combined_text: Optional[str] = Field(None, description="Texto combinado para embeddings")

class ReadProducto(BaseModel):
    code: str 
    title: str 
    subtitle: Optional[str] = None
    description: Optional[str] = None
    
    brand: Optional[str] = None
    model: Optional[str] = None
    year: Optional[str] = None
    category: Optional[str] = None
    price_usd: Optional[float] = None
    location: Optional[str] = None
    modality: Optional[str] = None

    thumbnail: Optional[str] = None
    images: Optional[List[str]] = None
    link: Optional[str] = None

    combined_text: Optional[str] = None