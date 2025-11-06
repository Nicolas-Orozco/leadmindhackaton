from typing import Optional
from datetime import datetime


class MessageEntity:
    def __init__(
            self,
            text: str,
            lead_id: int,
            sender: str,
            id: Optional[int] = None,
            timestamp: datetime = None
            ):
        self.text = text
        self.lead_id = lead_id
        self.sender = sender
        self.id = id
        self.timestamp = timestamp