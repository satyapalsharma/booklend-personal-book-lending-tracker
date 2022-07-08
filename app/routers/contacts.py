from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.contact import ContactCreate, ContactUpdate, ContactResponse
from app.services.contact_service import ContactService
from app.lib.errors import NotFoundError, ConflictError

router = APIRouter()


@router.post("/", response_model=ContactResponse, status_code=201)
def create_contact(
    contact_in: ContactCreate,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = ContactService(db)
        return service.create(contact_in)
    except ConflictError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@router.get("/{contact_id}", response_model=ContactResponse)
def get_contact(
    contact_id: int,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = ContactService(db)
        return service.get(contact_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@router.get("/", response_model=list[ContactResponse])
def list_contacts(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Annotated[Session, Depends(get_db)] = None,
):
    service = ContactService(db)
    contacts, _ = service.list(skip=skip, limit=limit)
    return contacts


@router.patch("/{contact_id}", response_model=ContactResponse)
def update_contact(
    contact_id: int,
    contact_in: ContactUpdate,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = ContactService(db)
        return service.update(contact_id, contact_in)
    except (NotFoundError, ConflictError) as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)


@router.delete("/{contact_id}", status_code=204)
def delete_contact(
    contact_id: int,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        service = ContactService(db)
        service.delete(contact_id)
    except NotFoundError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.message)
