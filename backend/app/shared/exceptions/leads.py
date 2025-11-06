from app.shared.exceptions.domain_exception import DomainException
from app.shared.exceptions.infra_exception import InfraException
class LeadNotFoundException(DomainException):
    def __init__(self, message: str = "Lead wasn't found", status_code: int = 404):
        super().__init__(message, status_code)


class LeadWasntAnalyzedYet(DomainException):
    def __init__(self, message: str = "Lead wasn't analyzed yet", status_code = 400):
        super().__init__(message, status_code)

class LeadOperationError(InfraException):
    def __init__(self, message: str = "Lead operation error", status_code = 500):
        super().__init__(message, status_code)