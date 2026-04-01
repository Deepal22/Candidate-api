from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import Base, engine, get_db
from app.models.candidate import Candidate
from app.schemas.candidate import CandidateCreate, CandidateStatusUpdate
import os

port = int(os.environ.get("PORT", 10000))

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/candidates")
def create_candidate(data: CandidateCreate, db: Session = Depends(get_db)):

    existing = db.query(Candidate).filter(Candidate.email == data.email).first()
    
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Candidate with this email already exists"
        )

    candidate = Candidate(**data.model_dump())
    db.add(candidate)
    db.commit()
    db.refresh(candidate)
    return candidate

@app.get("/candidates")
def get_candidates(status: str = None, db: Session = Depends(get_db)):
    query = db.query(Candidate)
    if status:
        query = query.filter(Candidate.status == status)
    return query.all()


@app.put("/candidates/{id}/status")
def update_status(id: int, data: CandidateStatusUpdate, db: Session = Depends(get_db)):
    candidate = db.query(Candidate).filter(Candidate.id == id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    
    candidate.status = data.status
    db.commit()
    return candidate


@app.get("/")
def home():
    return {"message": "API is running"}