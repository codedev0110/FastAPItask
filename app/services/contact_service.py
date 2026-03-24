from fastapi import BackgroundTasks
from sqlalchemy.orm import Session

from app.models.contact import ContactMessage
from app.schemas.contact import ContactRequest
from app.utils.email import send_contact_email


def submit_contact_message(db: Session, background_tasks: BackgroundTasks, payload: ContactRequest) -> None:
    record = ContactMessage(
        name=payload.name,
        email=payload.email,
        subject=payload.subject,
        message=payload.message,
    )
    db.add(record)
    db.commit()
    background_tasks.add_task(send_contact_email, payload)
