from app.modules.leads.domain.lead_repo import MetaLeadRepository
from app.modules.leads.domain.meta_lead import MetaLead

from typing import Optional

class GetLeadById:
    def __init__(
            self,
            lead_repo: MetaLeadRepository
            ):
        self.lead_repo = lead_repo


    async def execute(self, lead_id: int) -> Optional[MetaLead]:
        lead = await self.lead_repo.get_by_id(lead_id)

        return lead
