from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.database import get_session
from app.models import ReturnRequest, ReturnStatus

router = APIRouter()

@router.get("/available-returns")
def get_available_returns(session: Session = Depends(get_session)):
    """Returns all unassigned return requests a driver can pick up."""
    returns = session.exec(
        select(ReturnRequest).where(ReturnRequest.status == ReturnStatus.pending)
    ).all()
    return returns

@router.patch("/{return_id}/assign/{driver_id}")
def assign_driver(return_id: int, driver_id: int, session: Session = Depends(get_session)):
    r = session.get(ReturnRequest, return_id)
    if not r:
        return {"error": "Return not found"}
    r.driver_id = driver_id
    r.status = ReturnStatus.driver_assigned
    session.add(r)
    session.commit()
    return {"message": "Driver assigned", "return_id": return_id, "driver_id": driver_id}
