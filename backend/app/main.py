from fastapi.middleware.cors import CORSMiddleware

from app.modules.leads.interface import lead_router
from app.modules.openai_service.interface import openai_router
from app.modules.orchestrator.interface import orchestrator_router
from app.modules.faqs.interface import faqs_router
from app.modules.products.interface import product_route
from app.core.middlewares.middleware_manager import init_middlewares
from app.core.pydantic_settings import settings
from app.core.db_config import execute_engine
from app.core.logger.logging_config import configure_logger, logger

from fastapi import FastAPI
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logger()
    logger.info("Starting the API.. 🚀")

    await execute_engine()

    logger.info("Databases succesfully started ✅.")
    yield

    logger.info("🛑 Closing the API..")

app = FastAPI(title='OpenIA API Qualifier for Meta Leads Ads', lifespan=lifespan)
init_middlewares(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins = settings.ALLOW_ORIGINS,
    allow_credentials = True,
    allow_methods = ['*'],
    allow_headers = ['*']
)

app.include_router(lead_router.router)
app.include_router(openai_router.router)
app.include_router(orchestrator_router.router)
app.include_router(faqs_router.router)
app.include_router(product_route.router)

@app.get("/health")
@app.head("/health")
async def health():
    return {"status": "ok"}