from app.core.db_config import get_db_session
from app.core.logger.infra_repo import get_logger
from app.core.logger.repo import LoggerRepository
from app.modules.leads.domain.lead_repo import MetaLeadRepository
from app.modules.leads.infra.infra_lead_repo import InfraMetaLeadRepository

from sqlmodel.ext.asyncio.session import AsyncSession
from fastapi import Depends


def get_lead_repo(db_session: AsyncSession = Depends(get_db_session), logger: LoggerRepository = Depends(get_logger)) -> MetaLeadRepository:
    return InfraMetaLeadRepository(db_session, logger)