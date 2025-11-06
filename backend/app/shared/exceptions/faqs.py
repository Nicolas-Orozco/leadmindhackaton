from app.shared.exceptions.domain_exception import DomainException

class InvalidQuestionOrAnswer(DomainException):
    def __init__(self, message: str = "Question or Answer don't be empty or only contain spaces", status_code = 400):
        super().__init__(message, status_code)