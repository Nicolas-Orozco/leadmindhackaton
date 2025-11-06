from app.modules.leads.domain.lead_repo import MetaLeadRepository
from app.modules.leads.domain.meta_lead import MetaLead
from app.modules.leads.domain.message import MessageEntity
from app.shared.dto.meta_lead_dto import MetaLeadDTO

from app.shared.exceptions.leads import LeadOperationError

class PublishMetaLeadCase:
    def __init__(
            self,
            repo: MetaLeadRepository
            ):
        self.repo = repo


    async def exec(
            self,
            dto: MetaLeadDTO
    ) -> MetaLead:
        try:
            messages_entities = []
            if dto.messages:
                for msg in dto.messages:
                    messages_entities.append(
                        MessageEntity(
                        id=msg.id,
                        lead_id=msg.lead_id,
                        text=msg.text,
                        timestamp=msg.timestamp
                    )
                    )

            lead = MetaLead(
                id=dto.id,
                name=dto.name,
                email=dto.email,
                phone_number=dto.phone_number,
                interest_level=dto.interest_level,
                analyzed_at_utc=dto.analyzed_at_utc,
                status=dto.status,
                created_time_utc=dto.created_time_utc,
                messages=messages_entities
            )

            lead = await self.repo.save(lead)

        except LeadOperationError as e:
            raise e
        
        return lead

        
