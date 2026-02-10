from pydantic import BaseModel, Field
from typing import List, Dict

class Product(BaseModel):
    name: str
    slug: str
    description: str
    price: float = Field(gt=0)  # price must be > 0
    specifications: List[Dict[str, str]]
    images: List[str]
