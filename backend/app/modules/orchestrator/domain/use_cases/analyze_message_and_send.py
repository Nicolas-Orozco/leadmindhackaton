from app.modules.leads.domain.lead_repo import MetaLeadRepository
from app.modules.faqs.domain.faqs_repo import FAQSRepository
from app.modules.openai_service.domain.openai_repo import OpenIARepository
from app.modules.products.domain.product_repo import ProductRepository
from app.core.logger.repo import LoggerRepository

from app.modules.leads.domain.meta_lead import MetaLead

from datetime import datetime, timezone
from typing import Optional


class AnalyzeAndSendMessageCase:
    def __init__(
            self,
            lead_repo: MetaLeadRepository,
            faqs_repo: FAQSRepository,
            openai_repo: OpenIARepository,
            product_repo: ProductRepository,
            logger: LoggerRepository
            ):
        self.lead_repo: MetaLeadRepository = lead_repo
        self.faq_repo: FAQSRepository = faqs_repo
        self.openai_repo: OpenIARepository = openai_repo
        self.product_repo: ProductRepository = product_repo
        self.logger: LoggerRepository = logger

    async def execute(self, contact_number: str, content: str) -> Optional[str]:
        lead_to_use = await self.lead_repo.get_lead_by_phone(contact_number)

        if not lead_to_use:
            lead_to_use = MetaLead(
                phone_number=contact_number,
                created_time_utc=datetime.now(timezone.utc)
            )
            lead_to_use = await self.lead_repo.save(lead_to_use)

        await self.lead_repo.save_message(lead_to_use, content, "client")
        analysis_data = await self.openai_repo.generate_lead_resume(
            lead_resume=lead_to_use.lead_resume,
            content=content
        )
        lead_to_use.lead_resume = analysis_data.get("lead_resume", "")
        lead_to_use.scoring = analysis_data.get("scoring", lead_to_use.scoring)

        await self.lead_repo.save(lead_to_use)
        try:
            response_action = await self.openai_repo.analyze_message(content)
        except Exception as e:
            self.logger.error(f"Error en analyze_message: {e}")
            return "Hubo un error al analizar tu mensaje."

        if response_action == 'faq':
            try:
                answer_embedding = await self.openai_repo.generate_embedding(content)
                similar_faq_result = await self.faq_repo.search_similar_faq(answer_embedding)
                agent_response = similar_faq_result.answer
            except Exception as e:
                self.logger.error(f"Error al procesar FAQ: {e}")
                agent_response = "Lo siento, no pude obtener una respuesta de las FAQ."
        elif response_action == 'producto':
            try:
                self.logger.info(f"Generando embedding para el mensaje del cliente: {content[:50]}...")
                query_embedding = await self.openai_repo.generate_embedding(content)
                self.logger.info(f"Embedding generado (primeros 5 dims): {query_embedding[:5]}... total {len(query_embedding)} dims")

                similar_product = await self.product_repo.search_similar_embedding(query_embedding)
                self.logger.info(f"Resultado search_similar_embedding: {similar_product}")

                if similar_product is None:
                    self.logger.warning("No se encontró producto similar.")
                    agent_response = "No encontré un producto similar en el catálogo actualmente. ¿Podrías darme más detalles?"
                else:
                    self.logger.info(f"Producto similar encontrado: id={similar_product.id}, title={similar_product.title}")
                    agent_response = similar_product.combined_text
                    self.logger.info(f"Respuesta del agente: {str(agent_response)}")
            except Exception as e:
                self.logger.error(f"Error al procesar FAQ's Product: {e}")
                agent_response = "Lo siento, no pude obtener una respuesta de las FAQ."
        else:
            agent_response = "Gracias por tu mensaje. ¿Podrías darme un poco más de información para ayudarte mejor?"
        
        await self.lead_repo.save_message(lead_to_use, agent_response, "agent")

        return agent_response
