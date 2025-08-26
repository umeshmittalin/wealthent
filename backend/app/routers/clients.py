from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import SessionLocal
from ..models.models import Client
from ..auth.rbac import require_role

router = APIRouter(prefix="/clients", tags=["clients"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", dependencies=[Depends(require_role("Advisor","Compliance","Supervisor"))])
def list_clients(db: Session = Depends(get_db)):
    return db.query(Client).all()
