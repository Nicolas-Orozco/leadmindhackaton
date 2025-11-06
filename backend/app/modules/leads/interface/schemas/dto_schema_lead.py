from app.modules.leads.interface.schemas.pydantic_schema import MetaLeadRegisterSchema
from app.shared.dto.meta_lead_dto import MetaLeadDTO, MessageDTO
from typing import List


class DTOSchemaLeadMapper:
    @staticmethod
    def to_register_dto(schema: MetaLeadRegisterSchema) -> MetaLeadDTO:
        # Convertimos los mensajes del schema a DTOs, si existen
        messages_dto: List[MessageDTO] = [
            MessageDTO(
                text=msg.text,
                lead_id=msg.lead_id,
                timestamp=msg.timestamp,
                id=getattr(msg, "id", None),
                sender=msg.sender
            )
            for msg in (schema.messages or [])
        ]

        # Creamos el DTO principal del lead
        return MetaLeadDTO(
            email=schema.email,
            phone_number=schema.phone_number,
            name=getattr(schema, "name", None),
            scoring=schema.scoring,
            lead_resume=schema.lead_resume,
            interest_level=getattr(schema, "interest_level", None),
            analyzed_at_utc=getattr(schema, "analyzed_at_utc", None),
            status=schema.status,
            created_time_utc=schema.created_time_utc,
            messages=messages_dto
        )
