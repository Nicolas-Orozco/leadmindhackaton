from app.modules.orchestrator.interface.orchestrator_router import router
from app.modules.leads.interface.schemas.pydantic_schema import MetaLeadReadSchema
from app.modules.leads.interface.schemas.schema_mapper import MetaLeadSchemaMapper
from app.modules.orchestrator.interface.dependencies import get_analyze_lead_case

from app.modules.orchestrator.domain.use_cases.analyze_lead_case import AnalyzeLeadCase

from fastapi import status, Depends

@router.post(
    path="/analyze-lead",
    response_model=MetaLeadReadSchema,
    status_code=status.HTTP_200_OK,
    summary="OpenAI API analyze an lead"
)
async def analyze_lead(
    lead_id: int,
    case: AnalyzeLeadCase = Depends(get_analyze_lead_case)
) -> MetaLeadReadSchema:
    lead = await case.exec(lead_id)

    return MetaLeadSchemaMapper.to_schema(lead)


    