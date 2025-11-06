from app.modules.products.domain.product_entity import ProductEntity
from app.modules.products.interface.product_schema import ReadProducto


class ProductReadMapper:
    @staticmethod
    def to_schema(entity: ProductEntity) -> ReadProducto:
        return ReadProducto(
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
            combined_text=entity.combined_text,
        )

    @staticmethod
    def from_schema(schema: ReadProducto) -> ProductEntity:
        return ProductEntity(
            code=schema.code,
            title=schema.title,
            subtitle=schema.subtitle,
            description=schema.description,
            brand=schema.brand,
            model=schema.model,
            year=schema.year,
            category=schema.category,
            price_usd=schema.price_usd,
            location=schema.location,
            modality=schema.modality,
            thumbnail=schema.thumbnail,
            images=schema.images or [],
            link=schema.link,
            combined_text=schema.combined_text,
        )
