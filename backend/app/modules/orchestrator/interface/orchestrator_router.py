from fastapi import APIRouter

router = APIRouter(prefix="/o", tags=["orchestrator"])

from app.modules.orchestrator.interface.endpoints import analyze_lead, generate_faq_and_embedding, webhook_twilio