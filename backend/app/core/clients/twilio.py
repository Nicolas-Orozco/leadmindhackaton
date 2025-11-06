from twilio.rest import Client

from app.core.pydantic_settings import settings


twilio_client: Client = Client(settings.ACCOUNT_SID, settings.AUTH_TOKEN)