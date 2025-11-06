from sqlmodel import SQLModel, Field, Column
from pgvector.sqlalchemy import Vector
from typing import Optional, List
class FAQSTable(SQLModel, table=True):
    __tablename__ = "faqs"

    id: Optional[int] = Field(default=None, primary_key=True)
    question: str
    answer: str
    embedding: Optional[List[float]] = Field(sa_column=Column(Vector(1536)))