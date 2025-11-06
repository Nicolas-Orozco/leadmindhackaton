from app.modules.leads.domain.lead_repo import MetaLeadRepository
from app.modules.leads.domain.meta_lead import MetaLead
from typing import Optional


class SetLeadBotStatus:
    def __init__(self, lead_repo: MetaLeadRepository):
        self.lead_repo = lead_repo

    async def execute(self, lead_id: int, status: str) -> Optional[MetaLead]:
        lead = await self.lead_repo.get_by_id(lead_id)
        if not lead:
            return None

        lead.status = status
        await self.lead_repo.save(lead)

        return lead
