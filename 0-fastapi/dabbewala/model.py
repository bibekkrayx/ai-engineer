from datetime import datetime
from enum import Enum

from sqlmodel import SQLModel, Field
from typing import Optional

class OrderStatus(str, Enum):
    PREPARING = "preparing"
    PICKED_UP = "picked_up"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"

class Order(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_name: str
    delivery_address: str
    item: str
    status: OrderStatus = Field(default=OrderStatus.PREPARING)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

class OrderCreate(SQLModel):
    customer_name: str
    delivery_address: str
    item: str

class OrderUpdateStatus(SQLModel):
    status: Optional[OrderStatus] = None
    delivery_address: Optional[str] = None

class StatusLog(SQLModel):
    order_id: int
    old_status: str
    new_status: str
    created_at: datetime


