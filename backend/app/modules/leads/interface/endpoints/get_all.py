from app.modules.leads.interface.lead_router import router
from app.modules.leads.interface.schemas.pydantic_schema import MetaLeadReadSchema
from app.modules.leads.interface.dependencies import get_all_leads_case
from app.modules.leads.interface.schemas.schema_mapper import MetaLeadSchemaMapper

from app.modules.leads.domain.use_cases.get_all_case import GetAllLeadsCase

from typing import List
from fastapi import status, Depends, Query

@router.get(
    path="/",
    response_model=List[MetaLeadReadSchema],
    status_code=status.HTTP_200_OK,
    summary="Get all leads from db"
)
async def get_all_meta_leads(
    offset: int = Query(default=0, ge=0),
    limit:int = Query(default=20, le=50),
    use_case: GetAllLeadsCase = Depends(get_all_leads_case)
) -> List[MetaLeadReadSchema]:
    products = await use_case.exec(offset, limit)

    res = [
        MetaLeadSchemaMapper.to_schema(product)
        for product in products
    ]

    return res