from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

class PydanticSettings(BaseSettings):
    MAIN_DATABASE_URL: str
    BOB_API_PRODUCTS: str

    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str
    FROM_WHATSAPP: str

    ALLOW_ORIGINS: List[str]

    OPENAI_API_KEY:str
    SENDGRID_API_KEY: str

    LOG_DIR: str

    model_config = SettingsConfigDict(env_file='.env')

settings = PydanticSettings()