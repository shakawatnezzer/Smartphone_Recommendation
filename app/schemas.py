from pydantic import BaseModel
from typing import Optional

class SmartphoneBase(BaseModel):
    brand: str
    model: str
    price: float
    ram: int
    storage: int
    battery: int
    camera: int
    screen_size: float
    processor: str
    five_g: bool
    rating: float
    image_url: Optional[str] = None

class SmartphoneCreate(SmartphoneBase):
    pass

class Smartphone(SmartphoneBase):
    id: int

    class Config:
        from_attributes = True

class RecommendationRequest(BaseModel):
    min_price: float
    max_price: float
    preferred_brand: Optional[str] = None
    min_ram: Optional[int] = 4
    min_storage: Optional[int] = 64
    five_g_required: Optional[bool] = False