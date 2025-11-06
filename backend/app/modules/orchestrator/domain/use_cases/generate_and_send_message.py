from app.modules.leads.domain.lead_repo import MetaLeadRepository
from app.modules.openai_service.domain.openai_repo import OpenIARepository
from app.modules.twilio_wsp.domain.twilio_wsp_repo import TwilioWhatsAppRepository
from app.modules.faqs.domain.faqs_repo import FAQSRepository

from app.shared.exceptions.leads import LeadNotFoundException, LeadWasntAnalyzedYet

class GenerateAndSendMessageCase:
    def __init__(
            self,
            lead_repo: MetaLeadRepository,
            openai_repo: OpenIARepository,
            twilio_repo: TwilioWhatsAppRepository,
            faq_repo: FAQSRepository
            ):
        self.lead_repo: MetaLeadRepository = lead_repo
        self.openai_repo: OpenIARepository = openai_repo
        self.twilio_repo: TwilioWhatsAppRepository = twilio_repo
        self.faq_repo: FAQSRepository = faq_repo

    async def execute(self, lead_id: int) -> dict:
        try: 
            lead = await self.lead_repo.get_by_id(lead_id)
            lead._verify_status()
        except (LeadWasntAnalyzedYet, LeadNotFoundException) as e:
            raise e
        
        embedding = await self.openai_repo.generate_embedding(lead.message)
        
        faq_result = await self.faq_repo.search_similar_faq(embedding)

        message_to_send = await self.openai_repo.generate_marketing_message(faq_result.answer)

        return await self.twilio_repo.send_whatsapp_message(lead.phone_number, message_to_send)
        