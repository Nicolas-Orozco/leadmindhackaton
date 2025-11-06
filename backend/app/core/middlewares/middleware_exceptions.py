from app.shared.exceptions.domain_exception import DomainException
from app.shared.exceptions.infra_exception import InfraException
from app.core.logger.logging_config import logger

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

class MiddlewareExceptions:
    def register(self, app: FastAPI):
        @app.middleware("http")
        async def exception_middleware(request: Request, call_next):
            try:
                return await call_next(request)
            except DomainException as d:
                return JSONResponse(
                    status_code=d.status_code,
                    content=d.message
                )
            except InfraException as i:
                logger.error(f"Internal error: {str(i)}")
                return JSONResponse(
                    status_code=i.status_code,
                    content=i.message
                )
            except Exception as e:
                logger.exception(f"Unhandled exception: {str(e)}")
                return JSONResponse(
                    status_code=500,
                    content="Interval server error."
                ) 
