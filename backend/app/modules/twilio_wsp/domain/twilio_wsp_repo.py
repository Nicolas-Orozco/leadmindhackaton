from abc import ABC, abstractmethod

class TwilioWhatsAppRepository(ABC):
    @abstractmethod
    async def send_whatsapp_message(self, phone_number: str, message: str) -> dict:
        pass
