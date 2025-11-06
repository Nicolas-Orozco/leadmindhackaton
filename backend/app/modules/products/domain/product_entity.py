from __future__ import annotations
from typing import Optional, List

class ProductEntity:
    def __init__(
        self,
        id: Optional[int] = None,
        code: str = "",
        title: str = "",
        subtitle: Optional[str] = None,
        description: Optional[str] = None,
        brand: Optional[str] = None,
        model: Optional[str] = None,
        year: Optional[str] = None,
        category: Optional[str] = None,
        price_usd: Optional[float] = None,
        location: Optional[str] = None,
        modality: Optional[str] = None,
        thumbnail: Optional[str] = None,
        images: Optional[List[str]] = None,
        link: Optional[str] = None,
        embedding: Optional[List[float]] = None,
        combined_text: Optional[str] = None,
    ):
        self.id = id
        self.code = code
        self.title = title
        self.subtitle = subtitle
        self.description = description
        self.brand = brand
        self.model = model
        self.year = year
        self.category = category
        self.price_usd = price_usd
        self.location = location
        self.modality = modality
        self.thumbnail = thumbnail
        self.images = images or []
        self.link = link
        self.embedding = embedding or []
        self.combined_text = combined_text
