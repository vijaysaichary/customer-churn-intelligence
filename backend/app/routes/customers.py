"""Customer CRUD endpoints (Create, Read, Update, Delete)."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.customer import Customer
from app.schemas.customer import MAX_DB_INTEGER, CustomerCreate, CustomerResponse

# Every path below starts with /customers.
router = APIRouter(prefix="/customers", tags=["Customers"])

# FastAPI calls get_db() and passes the session into each endpoint.
DbSession = Annotated[Session, Depends(get_db)]


def find_customer(db: Session, customer_id: int) -> Customer:
    """Return the customer with this id, or respond with 404."""
    customer = None
    # An id too big for the database column cannot exist.
    if 0 < customer_id <= MAX_DB_INTEGER:
        customer = db.get(Customer, customer_id)
    if customer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found",
        )
    return customer


def save_changes(db: Session) -> None:
    """Commit, turning a duplicate email into a 409 response."""
    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()  # undo the failed change
        # 23505 is PostgreSQL's code for "unique value already exists".
        if getattr(error.orig, "sqlstate", None) != "23505":
            raise
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A customer with this email already exists",
        ) from None


@router.post("", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(data: CustomerCreate, db: DbSession):
    """Create a new customer."""
    customer = Customer(**data.model_dump())
    db.add(customer)
    save_changes(db)
    db.refresh(customer)  # load the generated id and created_at
    return customer


@router.get("", response_model=list[CustomerResponse])
def list_customers(db: DbSession):
    """Return all customers."""
    return db.scalars(select(Customer).order_by(Customer.id)).all()


@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer(customer_id: int, db: DbSession):
    """Return one customer."""
    return find_customer(db, customer_id)


@router.put("/{customer_id}", response_model=CustomerResponse)
def update_customer(customer_id: int, data: CustomerCreate, db: DbSession):
    """Replace all details of an existing customer."""
    customer = find_customer(db, customer_id)
    for field, value in data.model_dump().items():
        setattr(customer, field, value)
    save_changes(db)
    db.refresh(customer)
    return customer


@router.delete("/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer(customer_id: int, db: DbSession):
    """Delete a customer. A 204 response has no body."""
    customer = find_customer(db, customer_id)
    db.delete(customer)
    db.commit()
