from dataclasses import dataclass, field
from typing import Optional, List

@dataclass
class ProductDTO:
    id: Optional[int] = None
    code: str = ""
    title: str = ""
    subtitle: Optional[str] = None
    description: Optional[str] = None

    brand: Optional[str] = None
    model: Optional[str] = None
    year: Optional[str] = None
    category: Optional[str] = None
    price_usd: Optional[float] = None
    location: Optional[str] = None
    modality: Optional[str] = None

    thumbnail: Optional[str] = None
    images: List[str] = field(default_factory=list)
    link: Optional[str] = None

    embedding: List[float] = field(default_factory=list)
    combined_text: Optional[str] = None