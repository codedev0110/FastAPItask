import logging

from app.schemas.contact import ContactRequest

logger = logging.getLogger(__name__)


def send_contact_email(payload: ContactRequest) -> None:
    # Placeholder implementation; replace with real SMTP provider in production.
    logger.info(
        "Contact email simulated: from=%s subject=%s name=%s",
        payload.email,
        payload.subject,
        payload.name,
    )
