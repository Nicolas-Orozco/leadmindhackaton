from abc import ABC, abstractmethod
from typing import List

from app.shared.dto.meta_lead_dto import MetaLeadDTO
from app.shared.dto.product_dto import ProductDTO

class OpenIARepository(ABC):
    @abstractmethod
    async def analyze_lead(self, lead: MetaLeadDTO) -> MetaLeadDTO:
        pass

    @abstractmethod
    async def generate_embedding(self, text: str) -> List[float]:
        pass

    @abstractmethod
    async def generate_marketing_message(self, text: str) -> str:
        pass
    
    @abstractmethod
    async def analyze_message(self, message: str) -> str:
        pass

    @abstractmethod
    async def generate_msg_embedding_product(self, product: ProductDTO) -> ProductDTO:
        pass

    @abstractmethod
    async def generate_lead_resume(self, lead_resume: str, content: str) -> dict:
        pass