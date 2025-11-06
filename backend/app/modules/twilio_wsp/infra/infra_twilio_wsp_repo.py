from app.modules.twilio_wsp.domain.twilio_wsp_repo import TwilioWhatsAppRepository
from app.core.logger.repo import LoggerRepository

from twilio.rest import Client
from pydantic_settings import BaseSettings


class InfraTwilioWhatsAppRepository(TwilioWhatsAppRepository):
    def __init__(
            self,
            twilio_client: Client,
            settings: BaseSettings,
            logger_repo: LoggerRepository
            ):
        self.twilio_client: Client = twilio_client
        self.pydantic_settings: BaseSettings = settings
        self.logger_repo: LoggerRepository = logger_repo

    async def send_whatsapp_message(self, phone_number: str, message: str) -> dict:
        try:
            message_sent = await self.twilio_client.messages.create_async(
                from_=self.pydantic_settings.FROM_WHATSAPP,
                to=f"whatsapp:{phone_number}",
                body=message
            )

            return {"status": "sent", "sid": message_sent.sid, "to": phone_number}
        except Exception as e:
            self.logger_repo.error(f"Exception to send message: {str(e)}")

