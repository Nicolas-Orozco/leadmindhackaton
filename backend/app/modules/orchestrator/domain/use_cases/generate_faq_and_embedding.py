from app.modules.faqs.domain.faqs_repo import FAQSRepository
from app.modules.faqs.domain.faqs_entity import FAQSEntity
from app.modules.openai_service.domain.openai_repo import OpenIARepository

from app.shared.exceptions.faqs import InvalidQuestionOrAnswer

from app.shared.dto.faq_dto import FAQDTO


class GenerateFaqAndEmbeddingCase:
    def __init__(
            self,
            faq_repo: FAQSRepository,
            openai_repo: OpenIARepository
            ):
        self.faq_repo = faq_repo
        self.openai_repo = openai_repo

    async def execute(self, faq_dto: FAQDTO) -> dict:
        try:
            faq = FAQSEntity(
                question=faq_dto.question,
                answer=faq_dto.answer
            )
        except InvalidQuestionOrAnswer as e:
            raise e
        embedding = await self.openai_repo.generate_embedding(faq_dto.question)

        faq.embedding = embedding

        await self.faq_repo.save(faq)

        return {"message": "FAQ was succesfully load and embedded."}