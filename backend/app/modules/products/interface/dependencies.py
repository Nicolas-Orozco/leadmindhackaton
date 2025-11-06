from app.modules.products.domain.use_cases.publish_product_case import PublishProductCase
from app.modules.products.domain.product_repo import ProductRepository
from app.modules.products.interface.repo import get_product_repo
from app.modules.openai_service.domain.openai_repo import OpenIARepository
from app.modules.openai_service.interface.repo import get_openai_repo

from fastapi import Depends


def get_publish_product_case(
        product_repo: ProductRepository = Depends(get_product_repo),
        openai_repo: OpenIARepository = Depends(get_openai_repo)
        ) -> PublishProductCase:
    return PublishProductCase(product_repo, openai_repo)