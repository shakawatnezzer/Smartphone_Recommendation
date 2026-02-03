from sqlalchemy.orm import Session
from . import models, schemas

def get_smartphones(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Smartphone).offset(skip).limit(limit).all()

def create_smartphone(db: Session, smartphone: schemas.SmartphoneCreate):
    db_smartphone = models.Smartphone(**smartphone.dict())
    db.add(db_smartphone)
    db.commit()
    db.refresh(db_smartphone)
    return db_smartphone

def get_recommendations(db: Session, filters: schemas.RecommendationRequest):
    query = db.query(models.Smartphone)
    
    query = query.filter(
        models.Smartphone.price >= filters.min_price,
        models.Smartphone.price <= filters.max_price
    )
    
    if filters.preferred_brand:
        query = query.filter(models.Smartphone.brand == filters.preferred_brand)
    
    if filters.min_ram:
        query = query.filter(models.Smartphone.ram >= filters.min_ram)
    
    if filters.min_storage:
        query = query.filter(models.Smartphone.storage >= filters.min_storage)
    
    if filters.five_g_required:
        query = query.filter(models.Smartphone.five_g == True)
    
    return query.order_by(models.Smartphone.rating.desc()).limit(10).all()