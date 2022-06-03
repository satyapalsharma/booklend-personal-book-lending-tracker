from datetime import datetime
from sqlalchemy.orm import Session

from app.models.contact import Contact
from app.schemas.contact import ContactCreate, ContactUpdate
from app.lib.errors import NotFoundError, ConflictError
from app.lib.logger import logger


class ContactService:
    def __init__(self, db: Session):
        self.db = db

    def create(self, contact_in: ContactCreate) -> Contact:
        if contact_in.email:
            existing = (
                self.db.query(Contact)
                .filter(Contact.email == contact_in.email)
                .first()
            )
            if existing:
                raise ConflictError(
                    f"Contact with email {contact_in.email} already exists"
                )

        contact = Contact(**contact_in.model_dump())
        self.db.add(contact)
        self.db.commit()
        self.db.refresh(contact)
        logger.info("Created contact id=%s name=%s", contact.id, contact.name)
        return contact

    def get(self, contact_id: int) -> Contact:
        contact = self.db.query(Contact).filter(Contact.id == contact_id).first()
        if not contact:
            raise NotFoundError("Contact", contact_id)
        return contact

    def list(self, skip: int = 0, limit: int = 100) -> tuple[list[Contact], int]:
        query = self.db.query(Contact)
        total = query.count()
        contacts = query.offset(skip).limit(limit).all()
        return contacts, total

    def update(self, contact_id: int, contact_in: ContactUpdate) -> Contact:
        contact = self.get(contact_id)
        update_data = contact_in.model_dump(exclude_unset=True)

        if "email" in update_data and update_data["email"]:
            existing = (
                self.db.query(Contact)
                .filter(
                    Contact.email == update_data["email"],
                    Contact.id != contact_id,
                )
                .first()
            )
            if existing:
                raise ConflictError(
                    f"Contact with email {update_data['email']} already exists"
                )

        for field, value in update_data.items():
            setattr(contact, field, value)

        self.db.commit()
        self.db.refresh(contact)
        logger.info("Updated contact id=%s", contact.id)
        return contact

    def delete(self, contact_id: int) -> None:
        contact = self.get(contact_id)
        self.db.delete(contact)
        self.db.commit()
        logger.info("Deleted contact id=%s", contact_id)
