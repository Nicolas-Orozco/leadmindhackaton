from app.modules.faqs.domain.faqs_entity import FAQSEntity
from app.modules.faqs.infra.faq_model import FAQSTable


class ModelToEntityMapper:
    @staticmethod
    def to_entity(model: FAQSTable) -> FAQSEntity:
        return FAQSEntity(
            question=model.question,
            answer=model.answer,
            id=model.id,
            embedding=model.embedding
        )
    
    @staticmethod
    def to_model(entity: FAQSEntity) -> FAQSTable:
        return FAQSTable(
            question=entity.question,
            answer=entity.answer,
            embedding=entity.embedding
        )