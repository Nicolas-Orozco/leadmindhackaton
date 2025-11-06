from app.modules.leads.domain.meta_lead import MetaLead
from app.modules.leads.domain.message import MessageEntity
from app.modules.leads.infra.model_lead import MetaLeadTable, MessageTable


class MetaLeadMapper:
    @staticmethod
    def to_entity(lead_db: MetaLeadTable) -> MetaLead:
        messages = [
            MessageEntity(
                text=message.text,
                lead_id=lead_db.id,
                id=message.id,
                timestamp=message.timestamp,
                sender=message.sender
            )
            for message in lead_db.messages
        ]
        return MetaLead(
            id=lead_db.id,
            name=lead_db.name,
            email=lead_db.email,
            scoring=lead_db.scoring,
            lead_resume=lead_db.lead_resume,
            phone_number=lead_db.phone_number,
            interest_level=lead_db.interest_level,
            analyzed_at_utc=lead_db.analyzed_at_utc,
            status=lead_db.status,
            created_time_utc=lead_db.created_time_utc,
            messages=messages
        )
    
    @staticmethod
    def to_table_model(lead: MetaLead, lead_db: MetaLeadTable) -> MetaLeadTable:
        if lead_db:
            lead_db.analyzed_at_utc = lead.analyzed_at_utc
            lead_db.status = lead.status
            lead_db.interest_level = lead.interest_level
            lead_db.lead_resume = lead.lead_resume
            lead_db.scoring = lead.scoring
            return lead_db
        return MetaLeadTable(
            id=lead.id,
            name=lead.name,
            email=lead.email,
            scoring=lead.scoring,
            lead_resume=lead.lead_resume,
            phone_number=lead.phone_number,
            interest_level=lead.interest_level,
            analyzed_at_utc=lead.analyzed_at_utc or None,
            status=lead.status,
            created_time_utc=lead.created_time_utc,
            messages=[
                MessageTable(
                    id=msg.id,
                    lead_id=lead.id,
                    text=msg.text,
                    timestamp=msg.timestamp,
                    sender=msg.sender
                )
                for msg in lead.messages
            ] if lead.messages else []
        )