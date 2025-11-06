from app.modules.leads.interface.lead_router import router
from app.modules.leads.domain.use_cases.get_lead_by_id_case import GetLeadById
from app.modules.leads.interface.dependencies import get_get_lead_by_id_case

from app.modules.leads.interface.schemas.pydantic_schema import MetaLeadReadSchema
from app.modules.leads.interface.schemas.schema_mapper import MetaLeadSchemaMapper

from fastapi import status, Depends
from typing import Optional

@router.get(
    "/{id}",
    response_model=MetaLeadReadSchema,
    status_code=status.HTTP_200_OK
)
async def get_lead_by_id(
    lead_id: int,
    case: GetLeadById = Depends(get_get_lead_by_id_case)
) -> Optional[MetaLeadReadSchema]:
    lead = await case.execute(lead_id)

    return MetaLeadSchemaMapper.to_schema(lead)