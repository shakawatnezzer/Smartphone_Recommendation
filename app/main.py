from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smartphone Recommendation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Smartphone Recommendation API"}

@app.post("/smartphones/", response_model=schemas.Smartphone)
def create_smartphone(smartphone: schemas.SmartphoneCreate, db: Session = Depends(get_db)):
    return crud.create_smartphone(db=db, smartphone=smartphone)

@app.get("/smartphones/", response_model=list[schemas.Smartphone])
def read_smartphones(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    smartphones = crud.get_smartphones(db, skip=skip, limit=limit)
    return smartphones

@app.post("/recommendations/", response_model=list[schemas.Smartphone])
def get_recommendations(filters: schemas.RecommendationRequest, db: Session = Depends(get_db)):
    recommendations = crud.get_recommendations(db=db, filters=filters)
    return recommendations