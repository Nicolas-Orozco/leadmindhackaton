from dataclasses import dataclass, field
from typing import Optional, List

@dataclass
class FAQDTO:
    question: str
    answer: str
    id: Optional[int] = field(default=None)
    embedding: Optional[List[float]] = field(default=None)