"""Pydantic models that describe customer data."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

# The largest number a PostgreSQL INTEGER column can hold.
MAX_DB_INTEGER = 2_147_483_647


class CustomerCreate(BaseModel):
    """Data the client sends to create or update a customer (no id)."""

    name: str = Field(min_length=1, examples=["Asha Rao"])
    # A basic "something@something.something" check.
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", examples=["asha@example.com"])
    age: int = Field(ge=0, le=120, examples=[29])
    monthly_payment: float = Field(ge=0, allow_inf_nan=False, examples=[499.0])
    monthly_logins: int = Field(ge=0, le=MAX_DB_INTEGER, examples=[12])


class CustomerResponse(CustomerCreate):
    """Data the API sends back: the same fields plus id and created_at."""

    # Lets Pydantic read the values from a SQLAlchemy object.
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
