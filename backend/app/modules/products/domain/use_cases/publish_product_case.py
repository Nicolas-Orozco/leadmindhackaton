from app.modules.products.domain.product_repo import ProductRepository
from app.modules.openai_service.domain.openai_repo import OpenIARepository
from app.modules.products.domain.product_entity import ProductEntity

from app.shared.dto.product_dto import ProductDTO

class PublishProductCase:
    def __init__(
            self,
            product_repo: ProductRepository,
            openai_repo: OpenIARepository
            ):
        self.product_repo: ProductRepository = product_repo
        self.openai_repo: OpenIARepository = openai_repo

    async def execute(self, product_dto: ProductDTO) -> ProductEntity:
        enriched_dto: ProductDTO = await self.openai_repo.generate_msg_embedding_product(product_dto)

        product_entity = ProductEntity(
            code=enriched_dto.code,
            title=enriched_dto.title,
            subtitle=enriched_dto.subtitle,
            description=enriched_dto.description,
            brand=enriched_dto.brand,
            model=enriched_dto.model,
            year=enriched_dto.year,
            category=enriched_dto.category,
            price_usd=enriched_dto.price_usd,
            location=enriched_dto.location,
            modality=enriched_dto.modality,
            thumbnail=enriched_dto.thumbnail,
            images=enriched_dto.images or [],
            link=enriched_dto.link,
            embedding=enriched_dto.embedding,
            combined_text=enriched_dto.combined_text
        )

        await self.product_repo.save_product(product_entity)

        return product_entity


