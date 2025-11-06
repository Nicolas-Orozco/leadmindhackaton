from fastapi import APIRouter

router = APIRouter(prefix='/product', tags=["products"])

from app.modules.products.interface.endpoints import publish_product