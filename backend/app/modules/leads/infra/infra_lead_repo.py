from app.modules.leads.domain.lead_repo import MetaLeadRepository
from app.core.logger.repo import LoggerRepository
from app.modules.leads.domain.meta_lead import MetaLead
from app.modules.leads.infra.model_lead import MetaLeadTable, MessageTable
from app.modules.leads.infra.lead_mapper import MetaLeadMapper
from app.shared.exceptions.leads import LeadNotFoundException, LeadOperationError

from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import select
from sqlalchemy.orm import selectinload
from typing import List, Optional
from datetime import datetime, timezone

class InfraMetaLeadRepository(MetaLeadRepository):
    def __init__(
        self,
        session: AsyncSession,
        logger: LoggerRepository
    ):
        self.db_session: AsyncSession = session
        self.logger: LoggerRepository = logger

    async def _get_lead_table_by_id_non_raise(self, id: int) -> Optional[MetaLeadTable]:
        lead = await self.db_session.get(MetaLeadTable, id)
        if not lead:
            return None
        return lead
    
    async def get_by_id(self, id: int) -> MetaLead:
        # ⚡ Cargamos también los mensajes del lead (evita MissingGreenlet)
        statement = (
            select(MetaLeadTable)
            .options(selectinload(MetaLeadTable.messages))
            .where(MetaLeadTable.id == id)
        )

        result = await self.db_session.exec(statement)
        lead_db = result.one_or_none()

        if not lead_db:
            raise LeadNotFoundException()

        return MetaLeadMapper.to_entity(lead_db)

    async def get_all(
        self, 
        offset: int = 0,
        limit: int = 100,
    ) -> List[MetaLead]:
        # ⚡ Cargamos los leads con sus mensajes en una sola consulta
        statement = (
            select(MetaLeadTable)
            .options(selectinload(MetaLeadTable.messages))
            .offset(offset)
            .limit(limit)
        )

        leads: List[MetaLeadTable] = (await self.db_session.exec(statement)).all()

        return [
            MetaLeadMapper.to_entity(lead)
            for lead in leads
        ]

    async def delete_by_id(self, lead_id: int) -> None:
        try:
            lead = await self._get_lead_table_by_id_non_raise(lead_id)
            if not lead:
                raise LeadNotFoundException()

            await self.db_session.delete(lead)
            await self.db_session.commit()
        except SQLAlchemyError as e:
            await self.db_session.rollback()
            raise LeadOperationError() from e

    async def save(self, lead: MetaLead) -> MetaLead:
        try:
            lead_db = MetaLeadMapper.to_table_model(
                lead, 
                await self._get_lead_table_by_id_non_raise(lead.id)
            )

            self.db_session.add(lead_db)
            await self.db_session.commit()
            await self.db_session.refresh(lead_db)
        except SQLAlchemyError as e:
            self.logger.error(f"Traceback error {str(e)}")
            await self.db_session.rollback()
            raise LeadOperationError() from e

        return MetaLeadMapper.to_entity(lead_db)
    async def save_message(self, lead: MetaLead, content: str, sender: str) -> None:
        if not content or not content.strip():
            self.logger.warning("save_message: contenido vacío recibido")
            return

        try:
            # Crear la instancia del mensaje
            message_db = MessageTable(
                lead_id=lead.id,
                text=content.strip(),
                sender=sender,
                timestamp=datetime.now(timezone.utc)
            )

            self.db_session.add(message_db)
            await self.db_session.commit()
            await self.db_session.refresh(message_db)

            self.logger.info(f"Mensaje guardado correctamente para lead {lead.id} (sender={sender})")
        except SQLAlchemyError as e:
            await self.db_session.rollback()
            self.logger.error(f"Error guardando mensaje para lead {lead.id}: {str(e)}")
            raise LeadOperationError() from e

    async def get_lead_by_phone(self, phone_number: str) -> Optional[MetaLead]:
        statement = select(MetaLeadTable).where(MetaLeadTable.phone_number == phone_number).limit(1)
        result = await self.db_session.exec(statement)
        lead_db = result.first()
        return MetaLeadMapper.to_entity(lead_db) if lead_db else None