from app.modules.products.domain.product_entity import ProductEntity
from app.modules.products.infra.product_model import ProductTable


class ModelToEntityMapper:
    @staticmethod
    def to_entity(model: ProductTable) -> ProductEntity:
        return ProductEntity(
            id=model.id,
            code=model.code,
            title=model.title,
            subtitle=model.subtitle,
            description=model.description,
            brand=model.brand,
            model=model.model,
            year=model.year,
            category=model.category,
            price_usd=model.price_usd,
            location=model.location,
            modality=model.modality,
            thumbnail=model.thumbnail,
            images=model.images or [],
            link=model.link,
            embedding=list(model.embedding) if model.embedding is not None else [],
            combined_text=model.combined_text
        )

    @staticmethod
    def to_model(entity: ProductEntity) -> ProductTable:
        return ProductTable(
            id=entity.id,
            code=entity.code,
            title=entity.title,
            subtitle=entity.subtitle,
            description=entity.description,
            brand=entity.brand,
            model=entity.model,
            year=entity.year,
            category=entity.category,
            price_usd=entity.price_usd,
            location=entity.location,
            modality=entity.modality,
            thumbnail=entity.thumbnail,
            images=entity.images or [],
            link=entity.link,
            embedding=entity.embedding,
            combined_text=entity.combined_text
        )
