from abc import ABC, abstractmethod
from typing import List

from app.modules.leads.domain.meta_lead import MetaLead

class MetaLeadRepository(ABC):
    @abstractmethod
    async def get_all(self, offset: int, limit: int) -> List[MetaLead]:
        pass

    @abstractmethod
    async def delete_by_id(self, lead_id: int) -> None:
        pass

    @abstractmethod
    async def save(self, lead: MetaLead) -> MetaLead:
        pass
    @abstractmethod
    async def get_by_id(self, id: int) -> MetaLead:
        pass
    @abstractmethod
    async def save_message(self, lead: MetaLead, content: str, sender: str) -> None:
        pass
    @abstractmethod
    async def get_lead_by_phone(self, phone_number: str) -> MetaLead:
        pass