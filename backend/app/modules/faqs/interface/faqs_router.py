from fastapi import APIRouter

router = APIRouter(prefix="/faqs", tags=['faqs'])

from app.modules.faqs.interface.endpoints import get_all_faqs