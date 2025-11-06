from app.shared.exceptions.faqs import InvalidQuestionOrAnswer

from typing import Optional, List

class FAQSEntity:
    def __init__(
            self,
            question: str,
            answer: str,
            id: Optional[int] = None,
            embedding: Optional[List[float]] = None
        ):
        self._validate_question_answer(question, answer)
        self.question = question
        self.answer = answer
        self.id = id
        self.embedding = embedding

    def _validate_question_answer(self, question: str, answer: str) -> None:
        if not question or not question.strip() or not answer or not answer.strip():
            raise InvalidQuestionOrAnswer()