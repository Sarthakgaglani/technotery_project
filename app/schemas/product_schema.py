from pydantic import BaseModel
from typing import List

class Specification(BaseModel):
    key: str
    value: str

class Product(BaseModel):
    name: str
    slug: str
    description: str
    price: float
    specifications: List[Specification]
    images: List[str]
