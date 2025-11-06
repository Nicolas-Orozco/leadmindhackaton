from abc import ABC, abstractmethod
from typing import List

from app.modules.faqs.domain.faqs_entity import FAQSEntity

class FAQSRepository(ABC):
    @abstractmethod
    async def get_faqs(self, offset: int, limit: int) -> List[FAQSEntity]:
        pass

    @abstractmethod
    async def save(self, faq: FAQSEntity) -> None:
        pass

    @abstractmethod
    async def search_similar_faq(self, query_embedding: List[float]) -> FAQSEntity:
        pass