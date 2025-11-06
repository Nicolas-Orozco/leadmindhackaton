from sqlalchemy import DateTime as SADateTime
from sqlalchemy import Column
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from sqlalchemy.orm import Mapped

class MessageTable(SQLModel, table=True):
    __tablename__ = "message"

    id: Optional[int] = Field(default=None, primary_key=True)
    lead_id: int = Field(foreign_key="lead.id")
    text: str
    sender: str
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(SADateTime(timezone=True))
    )

    lead: Mapped[Optional["MetaLeadTable"]] = Relationship(back_populates="messages")

class MetaLeadTable(SQLModel, table=True):
    __tablename__ = "lead"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: Optional[str] = Field(default=None)
    email: Optional[str] = Field(default=None)
    phone_number: str = Field(index=True)
    scoring: int = Field(default=0)
    lead_resume: Optional[str] = Field(default=None)
    interest_level: Optional[str] = Field(default=None)
    analyzed_at_utc: Optional[datetime] = Field(
        default=None, 
        sa_column=Column(SADateTime(timezone=True))
    )
    status: str = Field(default="pending")
    created_time_utc: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(SADateTime(timezone=True))
    )

    messages: Mapped[List["MessageTable"]] = Relationship(
        back_populates="lead",
        sa_relationship_kwargs={"cascade": "all, delete-orphan", "lazy": "selectin"}
    )
