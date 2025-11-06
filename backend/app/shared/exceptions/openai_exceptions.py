from app.shared.exceptions.domain_exception import DomainException
from app.shared.exceptions.infra_exception import InfraException

class EmbeddingNotFoundOrEmpty(DomainException):
    def __init__(self, message: str = "Embedding was empty or not found", status_code = 404):
        super().__init__(message, status_code)

class EmbeddingGenerationError(InfraException):
    def __init__(self, message: str = "Internal's server error to generate embedding.", status_code = 500):
        super().__init__(message, status_code)

class TextGenerationError(InfraException):
    def __init__(self, message: str = "Internal's server error to generat embedding.", status_code = 500):
        super().__init__(message, status_code)