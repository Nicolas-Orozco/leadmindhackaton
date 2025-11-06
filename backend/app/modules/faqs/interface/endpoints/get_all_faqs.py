from app.modules.faqs.interface.faqs_router import router
from app.modules.faqs.interface.faq_schema import FAQSchemaPydantic
from app.modules.faqs.interface.dependencies import get_all_faqs_case
from app.modules.faqs.interface.mappers.schema_to_dto import FAQSchemaMapper
from app.modules.faqs.domain.use_cases.get_all_faqs_case import GetAllFAQSCase

from typing import List
from fastapi import Depends, status, Query

@router.get(
    path="/all",
    response_model=List[FAQSchemaPydantic],
    status_code=status.HTTP_200_OK
)
async def get_all_faqs(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=20, le=100),
    case: GetAllFAQSCase = Depends(get_all_faqs_case)
) -> List[FAQSchemaPydantic]:
    faqs = await case.execute(offset, limit)

    return [
        FAQSchemaMapper.entity_to_schema(faq)
        for faq in faqs
    ]