from app.modules.products.interface.product_schema import RegistrarProducto
from app.shared.dto.product_dto import ProductDTO

class ProductSchemaMapper:
    @staticmethod
    def to_dto(schema: RegistrarProducto) -> ProductDTO:
        return ProductDTO(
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
            combined_text=schema.combined_text
        )

    @staticmethod
    def dto_to_schema(dto: ProductDTO) -> RegistrarProducto:
        return RegistrarProducto(
            code=dto.code,
            title=dto.title,
            subtitle=dto.subtitle,
            description=dto.description,
            brand=dto.brand,
            model=dto.model,
            year=dto.year,
            category=dto.category,
            price_usd=dto.price_usd,
            location=dto.location,
            modality=dto.modality,
            thumbnail=dto.thumbnail,
            images=dto.images or [],
            link=dto.link,
            combined_text=dto.combined_text
        )
