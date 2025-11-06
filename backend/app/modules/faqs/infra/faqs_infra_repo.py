from app.modules.faqs.domain.faqs_repo import FAQSRepository
from app.modules.faqs.domain.faqs_entity import FAQSEntity

from app.modules.faqs.infra.faq_model import FAQSTable
from app.modules.faqs.infra.mappers.model_to_entity_mapper import ModelToEntityMapper

from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from typing import List, Optional


class InfraFAQSRepository(FAQSRepository):
    def __init__(
            self,
            db_session: AsyncSession
            ):
        self.db_session: AsyncSession = db_session


    async def save(self, faq: FAQSEntity) -> None:
        faq_db = ModelToEntityMapper.to_model(faq)

        self.db_session.add(faq_db)
        await self.db_session.commit()
        await self.db_session.refresh(faq_db)
    
    async def get_faqs(self, offset: int, limit: int) -> List[FAQSEntity]:
        statement = select(FAQSTable).offset(offset).limit(limit)

        faqs_db = (await self.db_session.exec(statement)).all()

        return [
            ModelToEntityMapper.to_entity(faq_db)
            for faq_db in faqs_db
        ]
    async def search_similar_faq(self, query_embedding: List[float]) -> Optional[FAQSEntity]:
        statement = select(FAQSTable).order_by(FAQSTable.embedding.op("<->")(query_embedding)).limit(1)

        result = (await self.db_session.exec(statement)).first()
        if not result:
            return None
        
        return ModelToEntityMapper.to_entity(result)