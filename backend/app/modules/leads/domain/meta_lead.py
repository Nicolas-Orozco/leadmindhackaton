from datetime import datetime
from typing import Optional, List

from app.modules.leads.domain.message import MessageEntity
from app.shared.exceptions.leads import LeadWasntAnalyzedYet

class MetaLead:
    def __init__(
            self,
            phone_number: str,
            id: Optional[int] = None,
            name: Optional[str] = None,
            email: Optional[str] = None,
            interest_level: Optional[str] = None,
            analyzed_at_utc: Optional[datetime] = None,
            scoring: int = 0,
            lead_resume: Optional[str] = None,
            status: str = 'pending',
            created_time_utc: Optional[datetime] = None,
            messages: List[MessageEntity] = None
            ):
        self.id = id
        self.name = name
        self.lead_resume = lead_resume
        self.scoring = scoring
        self.created_time_utc = created_time_utc
        self.email = email
        self.phone_number = phone_number
        self.interest_level = interest_level
        self.analyzed_at_utc = analyzed_at_utc
        self.status = status
        self.messages = messages

    def _verify_status(self) -> None:
        if not self.status or self.status == "pending":
            raise LeadWasntAnalyzedYet()