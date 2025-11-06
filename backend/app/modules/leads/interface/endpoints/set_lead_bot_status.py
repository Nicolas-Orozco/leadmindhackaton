from fastapi import status, Depends, APIRouter, HTTPException
from typing import Optional

from app.modules.leads.domain.use_cases.change_status_flag import SetLeadBotStatus
from app.modules.leads.interface.dependencies import get_set_lead_bot_status_case

from app.modules.leads.interface.schemas.pydantic_schema import MetaLeadReadSchema
from app.modules.leads.interface.schemas.schema_mapper import MetaLeadSchemaMapper

router = APIRouter()


@router.patch(
    "/{lead_id}/bot-status",
    response_model=MetaLeadReadSchema,
    status_code=status.HTTP_200_OK
)
async def set_lead_bot_status(
    lead_id: int,
    status_flag: str,  # 'pending' o 'check'
    case: SetLeadBotStatus = Depends(get_set_lead_bot_status_case)
) -> Optional[MetaLeadReadSchema]:
    updated_lead = await case.execute(lead_id, status_flag)
    return MetaLeadSchemaMapper.to_schema(updated_lead)
