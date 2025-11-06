from app.core.middlewares.middleware_exceptions import MiddlewareExceptions

from fastapi import FastAPI

class MiddlewareManager:
    def __init__(self, app: FastAPI):
        self.app: FastAPI = app
        self.middlewares = [
            MiddlewareExceptions()
        ]
        self._register_all()

    def _register_all(self):
        for middleware in self.middlewares:
            middleware.register(self.app)

def init_middlewares(app: FastAPI) -> MiddlewareManager:
    return MiddlewareManager(app)