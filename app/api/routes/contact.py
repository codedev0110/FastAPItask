from fastapi import APIRouter, BackgroundTasks, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.contact import ContactRequest, ContactResponse
from app.services.contact_service import submit_contact_message

router = APIRouter(prefix="/contact", tags=["contact"])


@router.post("", response_model=ContactResponse, status_code=status.HTTP_202_ACCEPTED)
async def contact(
    payload: ContactRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
) -> ContactResponse:
    submit_contact_message(db, background_tasks, payload)
    return ContactResponse(message="Your message has been received.")
