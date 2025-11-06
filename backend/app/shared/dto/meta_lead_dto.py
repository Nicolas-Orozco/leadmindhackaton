from dataclasses import dataclass, field
from typing import Optional, List
from datetime import datetime, timezone


@dataclass
class MessageDTO:
    id: Optional[int] = None
    lead_id: Optional[int] = None
    text: str = ""
    sender: str = "client"
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

@dataclass
class MetaLeadDTO:
    id: Optional[int] = None
    name: Optional[str] = None
    email: Optional[str] = None
    scoring: int = 0
    lead_resume: Optional[str] = None
    phone_number: str = ""
    interest_level: Optional[str] = None
    analyzed_at_utc: Optional[datetime] = None
    status: str = "pending"
    created_time_utc: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    messages: List[MessageDTO] = field(default_factory=list)
