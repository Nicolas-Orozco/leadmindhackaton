from pydantic import BaseModel, EmailStr, constr, ConfigDict, Field
from datetime import datetime, timezone
from typing import Optional, Annotated, List

class MessageRegisterSchema(BaseModel):
    text: Annotated[str, constr(max_length=500)]
    lead_id: Optional[int] = None
    sender: Annotated[str, constr(max_length=10)]
    timestamp: Optional[datetime] = Field(default_factory=lambda: datetime.now(timezone.utc))

class MessageReadSchema(BaseModel):
    id: int
    lead_id: int
    text: str
    sender: str
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)

class MetaLeadRegisterSchema(BaseModel):
    email: EmailStr
    phone_number: Annotated[str, constr(min_length=9, max_length=30)]
    name: Optional[str] = None
    interest_level: Optional[str] = None
    scoring: int = 0
    lead_resume: Optional[str] = None
    status: str = "pending"
    created_time_utc: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    messages: Optional[List[MessageRegisterSchema]] = []

class MetaLeadReadSchema(BaseModel):
    id: int
    name: Optional[str]
    email: Optional[str]
    phone_number: str
    scoring: int
    lead_resume: Optional[str]
    interest_level: Optional[str]
    analyzed_at_utc: Optional[datetime]
    status: str
    created_time_utc: datetime
    messages: List[MessageReadSchema] = []

    model_config = ConfigDict(from_attributes=True)

class FilteringLeadSchema(BaseModel):
    interest_level_utc: Optional[str] = None
    analyzed_at_utc: Optional[datetime] = None
    status: Optional[str] = None

