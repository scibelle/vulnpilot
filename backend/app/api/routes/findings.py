from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.core.database import get_db
from app.models.finding import Finding
from app.schemas.finding import FindingIn, FindingOut
from app.services.risk_engine.scoring import calculate_risk

router = APIRouter(prefix="/findings", tags=["findings"])

@router.post("", response_model=FindingOut, status_code=201)
def create_finding(payload: FindingIn, db: Session = Depends(get_db)):
    data = payload.model_dump()
    score = calculate_risk(
        data["cvss_score"], data["epss_score"], data["in_kev"],
        data["internet_exposed"], data["business_criticality"]
    )
    finding = Finding(**data, risk_score=score)
    db.add(finding)
    db.commit()
    db.refresh(finding)
    return finding

@router.get("", response_model=list[FindingOut])
def list_findings(db: Session = Depends(get_db)):
    return list(db.scalars(select(Finding).order_by(Finding.risk_score.desc())))

@router.get("/{finding_id}", response_model=FindingOut)
def get_finding(finding_id: int, db: Session = Depends(get_db)):
    finding = db.get(Finding, finding_id)
    if not finding:
        raise HTTPException(status_code=404, detail="Finding not found")
    return finding
