from datetime import datetime

from fastapi import APIRouter, Depends, Query
from sqlmodel import Session, select

from database import get_session
from model import Order, OrderCreate, OrderStatus

router  = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=Order)
def create_order(order: OrderCreate, session: Session = Depends(get_session)):
    db_order = Order(**order.model_dump())
    session.add(db_order)
    session.commit()
    session.refresh(db_order)
    return db_order

# get order with filter with pagination: status, created_date, skip, limit
@router.get("/", response_model=list[Order])
def get_orders(
        status: OrderStatus | None = Query(default=None, description="Filter by order status"),
        created_date: str | None = Query(default = None, description="Filter by created date"),
        skip: int = Query(0, ge=0),
        limit: int = Query(20, ge=1, le=100),
        session: Session = Depends(get_session)
):
    query = select(Order)

    if status:
        query = query.where(Order.status == status)

    if created_date:
        start = datetime.combine(created_date, datetime.min.time())
        end = datetime.combine(created_date, datetime.max.time())
        query = query.where(Order.created_at >= start, Order.created_at <= end)

    query = query.offset(skip).limit(limit)

    session.exec(query).all()
