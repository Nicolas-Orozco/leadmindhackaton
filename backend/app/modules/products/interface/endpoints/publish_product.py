from app.modules.products.interface.product_route import router
from app.modules.products.interface.product_schema import ReadProducto, RegistrarProducto
from app.modules.products.domain.use_cases.publish_product_case import PublishProductCase
from app.modules.products.interface.dependencies import get_publish_product_case

from app.modules.products.interface.schemas.schema_to_dto import ProductSchemaMapper
from app.modules.products.interface.schemas.schema_to_entity import ProductReadMapper

from fastapi import status, Depends

@router.post(
    "/",
    response_model= ReadProducto,
    status_code=status.HTTP_200_OK,
    summary="Publish a product"
)
async def publish_product(
    product_schema: RegistrarProducto,
    case: PublishProductCase = Depends(get_publish_product_case)
) -> ReadProducto:
    dto = ProductSchemaMapper.to_dto(product_schema)

    product = await case.execute(dto)

    return ProductReadMapper.to_schema(product)


    