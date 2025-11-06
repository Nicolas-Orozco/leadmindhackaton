from abc import ABC, abstractmethod
from app.modules.products.domain.product_entity import ProductEntity
from typing import List

class ProductRepository(ABC):
    @abstractmethod
    async def search_similar_embedding(self, embedding_arg: List[float]) -> ProductEntity:
        pass

    @abstractmethod
    async def save_product(self, product: ProductEntity) -> None:
        pass

    @abstractmethod
    async def get_by_id(self, product_id: int) -> ProductEntity:
        pass