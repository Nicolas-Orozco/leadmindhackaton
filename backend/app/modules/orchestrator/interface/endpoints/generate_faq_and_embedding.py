from app.modules.orchestrator.interface.orchestrator_router import router
from app.modules.faqs.interface.faq_schema import FAQSchemaPydantic
from app.modules.faqs.interface.mappers.schema_to_dto import FAQSchemaMapper

from app.modules.orchestrator.domain.use_cases.generate_faq_and_embedding import GenerateFaqAndEmbeddingCase
from app.modules.orchestrator.interface.dependencies import get_generate_faq_and_embedding_case

from fastapi import status, Depends

@router.post(
    "/generate-faq",
    status_code=status.HTTP_201_CREATED,
    summary="Generate an faq and his embedding"
    )
async def generate_faq(
    schema_faq: FAQSchemaPydantic,
    case: GenerateFaqAndEmbeddingCase = Depends(get_generate_faq_and_embedding_case)
) -> dict:
    dto = FAQSchemaMapper.to_dto(schema_faq)

    return await case.execute(dto)