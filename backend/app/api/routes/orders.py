from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.crud.product import get_products
from app.schemas.orders import OrderResponse,OrderCreate,OrderStatusUpdate 

router = APIRouter()
@router.post("/", response_model=OrderResponse, status_code=201)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    # Validate products and stock
    # Calculate total_amount
    # Create Order
    # Create OrderItem records
    # Decrement product stock
    # Commit transaction
    ...


@router.get("/", response_model=list[OrderResponse])
def list_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = db.get(Order, order_id)
    if not order:
        raise HTTPException(404, "Order not found")
    return order


@router.patch("/{order_id}", response_model=OrderResponse)
def update_status(order_id: int, status: OrderStatusUpdate, db: Session = Depends(get_db)):
    order = db.get(Order, order_id)
    if not order:
        raise HTTPException(404, "Order not found")

    order.status = status.status
    db.commit()
    db.refresh(order)
    return order