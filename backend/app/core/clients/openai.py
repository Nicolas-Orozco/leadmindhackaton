from openai import AsyncOpenAI

from app.core.pydantic_settings import settings

openai_client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

def get_openai_client() -> AsyncOpenAI:
    return openai_client