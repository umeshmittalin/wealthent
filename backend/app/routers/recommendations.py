from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import SessionLocal
from ..models.models import Recommendation, RecommendationItem
from ..auth.rbac import require_role

router = APIRouter(prefix="/reco", tags=["recommendations"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/create", dependencies=[Depends(require_role("Advisor"))])
def create_recommendation(client_id:int, db: Session = Depends(get_db)):
    rec = Recommendation(client_id=client_id, status="draft")
    db.add(rec); db.commit(); db.refresh(rec)
    return rec

@router.post("/{rec_id}/submit", dependencies=[Depends(require_role("Advisor"))])
def submit_for_review(rec_id:int, db: Session = Depends(get_db)):
    rec = db.get(Recommendation, rec_id)
    if not rec: raise HTTPException(404, "Not found")
    rec.status = "review"
    db.commit()
    return {"ok":True, "status":rec.status}

@router.post("/{rec_id}/approve", dependencies=[Depends(require_role("Compliance","Supervisor"))])
def approve(rec_id:int, db: Session = Depends(get_db)):
    rec = db.get(Recommendation, rec_id)
    if not rec: raise HTTPException(404, "Not found")
    rec.status = "approved"
    db.commit()
    return {"ok":True, "status":rec.status}
