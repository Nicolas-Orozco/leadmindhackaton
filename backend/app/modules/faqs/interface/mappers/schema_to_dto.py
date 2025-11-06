from app.modules.faqs.interface.faq_schema import FAQSchemaPydantic
from app.shared.dto.faq_dto import FAQDTO
from app.modules.faqs.domain.faqs_entity import FAQSEntity

class FAQSchemaMapper:
    @staticmethod
    def to_dto(schema: FAQSchemaPydantic) -> FAQDTO:
        return FAQDTO(
            question=schema.question,
            answer=schema.answer
        )
    @staticmethod
    def entity_to_schema(entity: FAQSEntity) -> FAQSchemaPydantic:
        return FAQSchemaPydantic(
            question=entity.question,
            answer=entity.answer,
            embedding=entity.embedding,
            id=entity.id
        )

