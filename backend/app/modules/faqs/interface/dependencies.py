from app.modules.faqs.domain.use_cases.get_all_faqs_case import GetAllFAQSCase
from app.modules.faqs.domain.faqs_repo import FAQSRepository
from app.modules.faqs.interface.repo import get_faqs_repo

from fastapi import Depends

def get_all_faqs_case(faqs_repo: FAQSRepository = Depends(get_faqs_repo)) -> GetAllFAQSCase:
    return GetAllFAQSCase(faqs_repo)