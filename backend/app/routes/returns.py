from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models import ReturnRequest, ReturnStatus
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class CreateReturnRequest(BaseModel):
    item_description: str
    pickup_address: str
    retailer_id: int
    customer_id: int
    item_photo_url: Optional[str] = None

@router.post("/")
def create_return(data: CreateReturnRequest, session: Session = Depends(get_session)):
    return_request = ReturnRequest(**data.dict())
    session.add(return_request)
    session.commit()
    session.refresh(return_request)
    return return_request

@router.get("/{return_id}")
def get_return(return_id: int, session: Session = Depends(get_session)):
    r = session.get(ReturnRequest, return_id)
    if not r:
        raise HTTPException(status_code=404, detail="Return not found")
    return r

@router.patch("/{return_id}/scan")
def scan_qr(return_id: int, qr_code: str, session: Session = Depends(get_session)):
    r = session.get(ReturnRequest, return_id)
    if not r:
        raise HTTPException(status_code=404, detail="Return not found")
    if r.qr_code != qr_code:
        raise HTTPException(status_code=400, detail="Invalid QR code")
    r.status = ReturnStatus.picked_up
    session.add(r)
    session.commit()
    return {"message": "Pickup confirmed", "status": r.status}
