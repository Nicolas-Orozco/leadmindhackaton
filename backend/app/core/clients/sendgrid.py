from sendgrid import SendGridAPIClient

from core.pydantic_settings import settings

sendgrid_client: SendGridAPIClient = SendGridAPIClient(api_key=settings.SENDGRID_API_KEY)