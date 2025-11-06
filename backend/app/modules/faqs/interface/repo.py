from app.modules.faqs.domain.faqs_repo import FAQSRepository
from app.modules.faqs.infra.faqs_infra_repo import InfraFAQSRepository

from app.core.db_config import get_db_session

from fastapi import Depends
from sqlmodel.ext.asyncio.session import AsyncSession


def get_faqs_repo(db_session: AsyncSession = Depends(get_db_session)) -> FAQSRepository:
    return InfraFAQSRepository(db_session)