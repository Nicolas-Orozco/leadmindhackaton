from fastapi import APIRouter

router = APIRouter(prefix="/leads", tags=['meta_leads', 'ads'])

from app.modules.leads.interface.endpoints import get_all, publish, get_by_id, set_lead_bot_status