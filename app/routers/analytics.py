from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import Sales


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)

@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):

    revenue = db.query(func.sum(Sales.total)).scalar() or 0

    orders = db.query(func.count(Sales.id)).scalar()

    products = db.query(func.count(func.distinct(Sales.product))).scalar()

    avg_sale = db.query(func.avg(Sales.total)).scalar() or 0

    return {
        "revenue": revenue,
        "orders": orders,
        "products": products,
        "average_sale": round(avg_sale,2)
    }

@router.get("/category")
def category_sales(db: Session = Depends(get_db)):

    data = db.query(

        Sales.category,

        func.sum(Sales.total)

    ).group_by(Sales.category).all()

    return data

@router.get("/insights")
def get_insights(db: Session = Depends(get_db)):

    revenue = db.query(func.sum(Sales.total)).scalar() or 0

    orders = db.query(func.count(Sales.id)).scalar() or 0

    avg_sale = db.query(func.avg(Sales.total)).scalar() or 0

    category = (
        db.query(
            Sales.category,
            func.sum(Sales.total).label("sales")
        )
        .group_by(Sales.category)
        .order_by(func.sum(Sales.total).desc())
        .first()
    )

    best_category = category[0] if category else "No Data"

    return {
        "revenue": revenue,
        "orders": orders,
        "average_sale": round(avg_sale,2),
        "best_category": best_category
    }