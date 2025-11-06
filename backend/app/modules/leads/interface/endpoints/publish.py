from app.modules.leads.interface.lead_router import router
from app.modules.leads.interface.schemas.pydantic_schema import MetaLeadReadSchema, MetaLeadRegisterSchema
from app.modules.leads.domain.use_cases.publish_case import PublishMetaLeadCase

from app.modules.leads.interface.dependencies import get_publish_lead_case
from app.modules.leads.interface.schemas.dto_schema_lead import DTOSchemaLeadMapper
from app.modules.leads.interface.schemas.schema_mapper import MetaLeadSchemaMapper

from fastapi import status, Depends

@router.post(
    path="/",
    response_model=MetaLeadReadSchema,
    status_code=status.HTTP_201_CREATED,
    summary="Publish an Lead"
)
async def publish_lead(
    schema_data: MetaLeadRegisterSchema,
    case: PublishMetaLeadCase = Depends(get_publish_lead_case)
):
    dto = DTOSchemaLeadMapper.to_register_dto(schema_data)

    lead = await case.exec(dto)

    return MetaLeadSchemaMapper.to_schema(lead)