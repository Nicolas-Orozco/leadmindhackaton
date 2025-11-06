from app.modules.faqs.domain.faqs_repo import FAQSRepository
from app.modules.faqs.domain.faqs_entity import FAQSEntity

from typing import List

class GetAllFAQSCase:
    def __init__(
            self,
            faqs_repo: FAQSRepository
            ):
        self.faq_repo = faqs_repo

    async def execute(self, offset: int, limit: int) -> List[FAQSEntity]:
        faqs = await self.faq_repo.get_faqs(offset, limit)

        return faqs