import logging

from fastapi import BackgroundTasks
from sqlalchemy.orm import Session

from app.models.contact import ContactMessage
from app.schemas.contact import ContactRequest
from app.utils.email import send_contact_email


logger = logging.getLogger(__name__)


def submit_contact_message(db: Session, background_tasks: BackgroundTasks, payload: ContactRequest) -> None:
    try:
        record = ContactMessage(
            name=payload.name,
            email=payload.email,
            subject=payload.subject,
            message=payload.message,
        )
        db.add(record)
        db.commit()
    except Exception:
        db.rollback()
        logger.exception("Failed to persist contact message (safe mock will continue).")

    try:
        background_tasks.add_task(send_contact_email, payload)
    except Exception:
        logger.exception("Failed to schedule background email task (safe mock will continue).")
