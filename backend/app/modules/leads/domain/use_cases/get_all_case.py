from app.modules.leads.domain.lead_repo import MetaLeadRepository
from app.modules.leads.domain.meta_lead import MetaLead

from typing import List

class GetAllLeadsCase:
    def __init__(
            self,
            repo: MetaLeadRepository
            ):
        self.repo = repo


    async def exec(
            self,
            offset: int,
            limit: int
            )->List[MetaLead]:
        leads_db = await self.repo.get_all(offset, limit)

        return leads_db

