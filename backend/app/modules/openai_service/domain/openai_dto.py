from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class ActionResponseDTO:
    action: str
    created_time_utc: Optional[datetime]