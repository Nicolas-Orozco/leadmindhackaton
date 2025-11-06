from app.modules.leads.domain.meta_lead import MetaLead

from app.modules.leads.interface.schemas.pydantic_schema import MetaLeadReadSchema, MessageReadSchema
from typing import List


class MetaLeadSchemaMapper:
    @staticmethod
    def to_schema(lead: MetaLead) -> MetaLeadReadSchema:
        # Convertimos los mensajes de la entidad a schema
        messages: List[MessageReadSchema] = [
            MessageReadSchema(
                id=msg.id,
                lead_id=msg.lead_id,
                text=msg.text,
                timestamp=msg.timestamp,
                sender=msg.sender
            )
            for msg in (lead.messages or [])
        ]

        # Retornamos el schema completo del lead
        return MetaLeadReadSchema(
            id=lead.id,
            name=lead.name,
            email=lead.email,
            scoring=lead.scoring,
            lead_resume=lead.lead_resume,
            phone_number=lead.phone_number,
            interest_level=lead.interest_level,
            analyzed_at_utc=lead.analyzed_at_utc,
            status=lead.status,
            created_time_utc=lead.created_time_utc,
            messages=messages
        )
