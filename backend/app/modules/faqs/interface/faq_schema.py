from pydantic import BaseModel, constr
from typing import Annotated, Optional, List

class FAQSchemaPydantic(BaseModel):
    question: Annotated[str, constr(min_length=5, max_length=500)]
    answer: Annotated[str, constr(min_length=5, max_length=500)]
    embedding: Optional[List[float]] = None
    id: Optional[int] = None