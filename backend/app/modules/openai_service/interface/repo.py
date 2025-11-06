from app.core.clients.openai import get_openai_client
from app.modules.openai_service.domain.openai_repo import OpenIARepository
from app.modules.openai_service.infra.infra_openai_repo import InfraOpenIARepository
from app.core.logger.infra_repo import get_logger
from app.core.logger.repo import LoggerRepository

from openai import OpenAI
from fastapi import Depends

def get_openai_repo(client: OpenAI = Depends(get_openai_client), logger: LoggerRepository = Depends(get_logger)) -> OpenIARepository:
    return InfraOpenIARepository(client, logger)