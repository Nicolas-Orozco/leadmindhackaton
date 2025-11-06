from app.modules.products.domain.product_repo import ProductRepository
from app.modules.products.infra.infra_product_repo import InfraProductRepository
from app.core.logger.repo import LoggerRepository
from app.core.logger.infra_repo import get_logger
from app.core.db_config import get_db_session

from sqlmodel.ext.asyncio.session import AsyncSession
from fastapi import Depends

def get_product_repo(db_session: AsyncSession = Depends(get_db_session), logger: LoggerRepository = Depends(get_logger)) -> ProductRepository:
    return InfraProductRepository(db_session, logger)
