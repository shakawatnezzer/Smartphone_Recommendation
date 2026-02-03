from sqlalchemy import Column, Integer, String, Float, Boolean
from .database import Base

class Smartphone(Base):
    __tablename__ = "smartphones"

    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String, index=True)
    model = Column(String)
    price = Column(Float)
    ram = Column(Integer)
    storage = Column(Integer)
    battery = Column(Integer)
    camera = Column(Integer)
    screen_size = Column(Float)
    processor = Column(String)
    five_g = Column(Boolean, default=False)
    rating = Column(Float)
    image_url = Column(String, nullable=True)