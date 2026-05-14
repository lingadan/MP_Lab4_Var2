from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func


from backend.app.database import SessionLocal
from backend.app.models import Product, Customer, Order, OrderItem, StatusEnum

router = APIRouter(prefix="/api")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/products")
def get_products(category: str = None, db: Session = Depends(get_db)):
    query = db.query(Product)
    if category:
        query = query.filter(Product.category == category)
    return query.all()

@router.get("/top-products")
def top_products(db: Session = Depends(get_db)):
    results = (
        db.query(
            OrderItem.product_name,
            func.count(OrderItem.order_id.distinct()).label("order_count")
        )
        .group_by(OrderItem.product_name)
        .order_by(func.count(OrderItem.order_id.distinct()).desc())
        .limit(5)
        .all()
    )
    return [{"product_name": name, "orders_count": count} for name, count in results]

@router.get("/revenue")
def revenue(db: Session = Depends(get_db)):

    total = db.query(func.sum(Order.total)).filter(
        Order.status.in_([StatusEnum.delivered, StatusEnum.paid])
    ).scalar() or 0.0
    return {"total_revenue": total}
@router.get("/")
def hello_index():
    return {
        "message": "База данных запущена!"
    }

@router.get("/customers")
def get_customers(db: Session = Depends(get_db)):
    return db.query(Customer).all()

@router.get("/orders")
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()
