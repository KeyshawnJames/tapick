from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
from enum import Enum
import uuid


class UserRole(str, Enum):
    customer = "customer"
    driver = "driver"


class ReturnStatus(str, Enum):
    pending = "pending"
    driver_assigned = "driver_assigned"
    picked_up = "picked_up"
    at_store = "at_store"
    completed = "completed"
    failed = "failed"


# ── User ────────────────────────────────────────────────────
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    full_name: str
    phone: Optional[str] = None
    role: UserRole
    created_at: datetime = Field(default_factory=datetime.utcnow)

    returns: List["ReturnRequest"] = Relationship(back_populates="customer")


# ── Retailer ────────────────────────────────────────────────
class Retailer(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    return_policy_url: Optional[str] = None
    return_window_days: int = 30
    address: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    returns: List["ReturnRequest"] = Relationship(back_populates="retailer")


# ── Return Request ───────────────────────────────────────────
class ReturnRequest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    qr_code: str = Field(default_factory=lambda: str(uuid.uuid4()), unique=True)
    status: ReturnStatus = Field(default=ReturnStatus.pending)
    item_description: str
    item_photo_url: Optional[str] = None
    pickup_address: str
    fee: float = Field(default=9.99)

    customer_id: Optional[int] = Field(default=None, foreign_key="user.id")
    driver_id: Optional[int] = Field(default=None, foreign_key="user.id")
    retailer_id: Optional[int] = Field(default=None, foreign_key="retailer.id")

    customer: Optional[User] = Relationship(
        back_populates="returns",
        sa_relationship_kwargs={"foreign_keys": "[ReturnRequest.customer_id]"}
    )
    retailer: Optional[Retailer] = Relationship(back_populates="returns")

    created_at: datetime = Field(default_factory=datetime.utcnow)
    picked_up_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
