from sqlmodel import SQLModel, Field, Column, ARRAY
from sqlalchemy import String
from pgvector.sqlalchemy import Vector
from typing import Optional, List

class ProductTable(SQLModel, table=True):
    __tablename__ = "product"

    id: Optional[int] = Field(default=None, primary_key=True)
    code: str = Field(index=True, nullable=False)
    title: str = Field(nullable=False)
    subtitle: Optional[str] = Field(default=None)
    description: Optional[str] = Field(default=None)

    brand: Optional[str] = Field(default=None)
    model: Optional[str] = Field(default=None)
    year: Optional[str] = Field(default=None)
    category: Optional[str] = Field(default=None)
    price_usd: Optional[float] = Field(default=None)
    location: Optional[str] = Field(default=None)
    modality: Optional[str] = Field(default=None)

    thumbnail: Optional[str] = Field(default=None)
    images: Optional[List[str]] = Field(sa_column=Column(ARRAY(String)))
    link: Optional[str] = Field(default=None)

    embedding: Optional[List[float]] = Field(sa_column=Column(Vector(1536)))
    combined_text: Optional[str] = Field(default=None)