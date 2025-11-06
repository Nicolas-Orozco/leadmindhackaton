from app.modules.orchestrator.domain.use_cases.analyze_lead_case import AnalyzeLeadCase
from app.modules.orchestrator.domain.use_cases.generate_faq_and_embedding import GenerateFaqAndEmbeddingCase
from app.modules.orchestrator.domain.use_cases.analyze_message_and_send import AnalyzeAndSendMessageCase

from app.modules.openai_service.domain.openai_repo import OpenIARepository
from app.modules.leads.domain.lead_repo import MetaLeadRepository
from app.modules.faqs.domain.faqs_repo import FAQSRepository
from app.modules.products.domain.product_repo import ProductRepository
from app.core.logger.repo import LoggerRepository

from app.modules.leads.interface.repo import get_lead_repo
from app.modules.openai_service.interface.repo import get_openai_repo
from app.modules.faqs.interface.repo import get_faqs_repo
from app.modules.products.interface.repo import get_product_repo
from app.core.logger.infra_repo import get_logger

from fastapi import Depends


def get_analyze_lead_case(
        openai_repo:OpenIARepository = Depends(get_openai_repo),
        lead_repo: MetaLeadRepository =Depends(get_lead_repo)
) -> AnalyzeLeadCase:
    return AnalyzeLeadCase(openai_repo, lead_repo)

def get_generate_faq_and_embedding_case(
        faqs_repo: FAQSRepository = Depends(get_faqs_repo),
        openai_repo: OpenIARepository = Depends(get_openai_repo)
) -> GenerateFaqAndEmbeddingCase:
    return GenerateFaqAndEmbeddingCase(faqs_repo, openai_repo)

def get_analyze_and_send_message_case(
        lead_repo: MetaLeadRepository = Depends(get_lead_repo),
        openai_repo: OpenIARepository = Depends(get_openai_repo),
        faqs_repo: FAQSRepository = Depends(get_faqs_repo),
        product_repo: ProductRepository = Depends(get_product_repo),
        logger: LoggerRepository = Depends(get_logger)
) -> AnalyzeAndSendMessageCase:
    return AnalyzeAndSendMessageCase(lead_repo=lead_repo, openai_repo=openai_repo, faqs_repo=faqs_repo, product_repo=product_repo, logger=logger)



