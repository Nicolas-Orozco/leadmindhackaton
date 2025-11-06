from app.modules.openai_service.domain.openai_repo import OpenIARepository
from app.core.logger.repo import LoggerRepository
from app.shared.dto.meta_lead_dto import MetaLeadDTO
from app.shared.dto.product_dto import ProductDTO
from app.shared.exceptions.openai_exceptions import EmbeddingNotFoundOrEmpty, EmbeddingGenerationError, TextGenerationError

from openai import AsyncOpenAI, APIError, APIConnectionError, Timeout, RateLimitError
from openai.resources.chat.completions.completions import ChatCompletion
from json import loads, dumps
from datetime import datetime, timezone
from asyncio import sleep
from typing import List
import json

class InfraOpenIARepository(OpenIARepository):
    def __init__(
            self,
            client: AsyncOpenAI,
            logger: LoggerRepository
            ):
        self.client: AsyncOpenAI = client
        self.logger: LoggerRepository = logger
    async def analyze_lead(self, lead: MetaLeadDTO) -> MetaLeadDTO:
        response: ChatCompletion = await self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Eres un analista de leads. Recibirás un objeto JSON con datos de un lead."
                        "Tu tarea es analizar el mensaje y nivel de interés y devolver solo un objeto JSON válido (sin comentarios, texto adicional ni explicación)."
                        "El campo interest_level debe ser uno de: 'HOT', 'WARM', 'COLD'."
                        "El campo status debe actualizarse a 'analyzed'."
                        "Ejemplo de salida esperada:"
                        "{ 'email': 'ejemplo@gmail.com', 'phone': '12345678', 'message': 'Estoy interesado en su producto.', 'interest_level': 'WARM', 'status': 'analyzed'"
                    )
                },
                {
                    "role": "user",
                    "content": (
                        "Analiza el siguiente lead: "
                        f"{dumps({ 'email': lead.email, 'phone': lead.phone_number, 'interest_level': '', 'status': 'pending' })}"
                    )
                }
            ]
        )
        analysis = response.choices[0].message.content.strip()
        try:
            analysis_data = loads(analysis)
        except Exception as e:
            raise ValueError(f"Invalid JSON returned by model: {analysis}") from e

        return MetaLeadDTO(
            id=lead.id,
            email=lead.email,
            phone_number=lead.phone_number,
            message=lead.message,
            interest_level=analysis_data["interest_level"],
            product_interest=lead.product_interest,
            analyzed_at_utc=datetime.now(timezone.utc),
            status=analysis_data["status"],
            created_time_utc=lead.created_time_utc
        )
    
    async def generate_embedding(self, text: str) -> List[float]:
        max_retries = 3
        delay = 2
        for attempt in range(1, max_retries + 1):
            try:
                response = await self.client.embeddings.create(
                    model="text-embedding-3-small",
                    input=text
                )

                embedding = response.data[0].embedding
                if not embedding:
                    raise EmbeddingNotFoundOrEmpty()
                
                return embedding
            except (APIConnectionError, Timeout) as e:
                if attempt == max_retries:
                    raise EmbeddingGenerationError()
                await sleep(delay)
            except RateLimitError as e:
                if attempt == max_retries:
                    raise EmbeddingGenerationError()
                await sleep(delay*attempt)
            except APIError as e:
                raise EmbeddingGenerationError() from e
            
    async def generate_marketing_message(self, text: str) -> str:
        try:
            response = await self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Eres un experto en marketing digital especializado en respuestas breves y atractivas para WhatsApp. "
                            "Con base en la respuesta ideal que te daré, crea un mensaje final con tono positivo, persuasivo y profesional. "
                            "Devuelve únicamente el texto del mensaje, sin explicaciones ni preguntas adicionales."
                        )
                    },
                    {
                        "role": "user",
                        "content": (
                            "Genera la respuesta en base a la respuesta ideal: "
                            f"{text}"
                        )
                    }
                ]
            )
            message = response.choices[0].message.content.strip()

            return message
        except (APIConnectionError, Timeout) as e:
            raise TextGenerationError()
        except RateLimitError:
            raise TextGenerationError("Rate Limit reached.")
        except APIError as e:
            raise TextGenerationError()
        except Exception as e:
            raise Exception(f"Error inesperado al generar mensaje de marketing: {e}")


    async def analyze_message(self, message: str) -> str:
        try:
            response = await self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Eres un clasificador inteligente. "
                            "Tu tarea es analizar el mensaje del cliente "
                            "y responder con una sola palabra, sin explicación adicional:\n"
                            "- 'faq' si es una pregunta general (como envíos, horarios, etc.)\n"
                            "- 'producto' si se refiere a un producto específico."
                        )
                    },
                    {
                        "role": "user",
                        "content": message
                }
                ],
                temperature=0,
                max_tokens=10
            )

            action = response.choices[0].message.content.strip().lower()

            if action not in {"faq", "producto"}:
                return 'faq'

            return action
        except (APIConnectionError, Timeout) as e:
            raise TextGenerationError()
        except RateLimitError:
            raise TextGenerationError("Rate Limit reached.")
        except APIError as e:
            raise TextGenerationError()
        except Exception as e:
            raise Exception(f"Error inesperado al generar mensaje de marketing: {e}")
        
    async def generate_msg_embedding_product(self, product: ProductDTO) -> ProductDTO:
        try:
            combined_text = (
                f"Producto: {product.title}\n"
                f"Código: {product.code}\n"
                f"Marca: {product.brand or 'N/A'}\n"
                f"Modelo: {product.model or 'N/A'}\n"
                f"Año: {product.year or 'N/A'}\n"
                f"Categoría: {product.category or 'N/A'}\n"
                f"Precio (USD): {product.price_usd or 'No especificado'}\n"
                f"Ubicación: {product.location or 'No especificada'}\n"
                f"Modalidad: {product.modality or 'No especificada'}\n"
                f"Descripción: {product.description or 'Sin descripción'}\n"
                f"Enlace: {product.link or 'No disponible'}"
            )

            embedding_response = await self.client.embeddings.create(
                model="text-embedding-3-small",
                input=combined_text,
            )
            embedding_vector = embedding_response.data[0].embedding

            chat_response = await self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Eres un asesor comercial experto. Tu tarea es describir productos "
                            "de forma confiable, profesional y atractiva para clientes interesados. "
                            "Usa un tono cordial, claro y breve, sin inventar información."
                        ),
                    },
                    {
                        "role": "user",
                        "content": (
                            f"Genera una descripción comercial profesional para este producto:\n\n{combined_text}"
                        ),
                    },
                ],
                temperature=0.7,
            )
            ai_message = chat_response.choices[0].message.content.strip()

            product.embedding = embedding_vector
            product.combined_text = ai_message

            return product

        except (APIConnectionError, Timeout) as e:
            raise TextGenerationError()
        except Exception as e:
            raise RuntimeError(f"Error al generar embedding y mensaje del producto: {e}")

    async def generate_lead_resume(self, lead_resume: str, content: str) -> dict:
        if not content or not content.strip():
            self.logger.warning("generate_lead_resume: contenido vacío recibido")
            return {"lead_resume": lead_resume or ""}

        try:
            system_message = (
                "Eres un asistente experto en análisis de leads comerciales. "
                "Debes generar un JSON con dos campos: "
                "'lead_resume' (resumen conciso del cliente en 2-3 líneas) "
                "y 'scoring' (nivel de interés del cliente, entre 0.0 y 100.0). "
                "Evalúa el scoring considerando la actitud del cliente, "
                "su urgencia, claridad en la intención de compra o necesidad real. "
                "No inventes información. Responde ÚNICAMENTE con un JSON válido."
            )

            messages = [{"role": "system", "content": system_message}]

            if lead_resume:
                messages.append({
                    "role": "user",
                    "content": (
                        f"Resumen actual del cliente:\n{lead_resume}\n\n"
                        f"Nuevo mensaje recibido:\n{content}\n\n"
                        "Actualiza el resumen y recalcula el scoring global."
                    )
                })
            else:
                messages.append({
                    "role": "user",
                    "content": (
                        f"Mensaje del cliente:\n{content}\n\n"
                        "Genera el resumen inicial y asigna un scoring basado en el interés del cliente."
                    )
                })

            response = await self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                temperature=0.3,
                max_tokens=200,
                response_format={"type": "json_object"}
            )

            content_str = response.choices[0].message.content.strip()
            
            data = json.loads(content_str)

            if not isinstance(data, dict) or "lead_resume" not in data or "scoring" not in data:
                raise ValueError("La respuesta no tiene el formato esperado")

            self.logger.info("Resumen y scoring generados correctamente.")
            return data

        except Exception as e:
            self.logger.error(f"Error en generate_lead_resume: {e}")
            return {"lead_resume": lead_resume or ""}
