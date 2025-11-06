from app.modules.leads.domain.lead_repo import MetaLeadRepository


class DeleteMetaLeadCase:
    def __init__(
            self,
            repo: MetaLeadRepository
            ):
        self.repo: MetaLeadRepository = repo

    async def exec(
            self,
            lead_id: int 
    ) -> None:
        await self.repo.delete_by_id(lead_id)