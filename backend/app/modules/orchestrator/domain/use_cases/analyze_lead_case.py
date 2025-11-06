from app.modules.openai_service.domain.openai_repo import OpenIARepository
from app.modules.leads.domain.lead_repo import MetaLeadRepository
from app.modules.leads.domain.meta_lead import MetaLead
from app.shared.exceptions.leads import LeadNotFoundException

class AnalyzeLeadCase:
    def __init__(
            self,
            openia_repo: OpenIARepository,
            lead_repo: MetaLeadRepository
            ):
        self.openai_repo: OpenIARepository = openia_repo
        self.lead_repo: MetaLeadRepository = lead_repo

    async def exec(
            self,
            lead_id: int
    ) -> MetaLead:
        try:
            lead: MetaLead = await self.lead_repo.get_by_id(lead_id)
            
            lead: MetaLead = await self.openai_repo.analyze_lead(lead)

        except (LeadNotFoundException, ValueError) as e:
            raise e
        
        lead: MetaLead = await self.lead_repo.save(lead)

        return lead
