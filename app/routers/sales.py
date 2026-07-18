from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Sales
from app.schemas import SalesCreate
from fastapi import UploadFile, File
import pandas as pd

router = APIRouter(
    prefix="/sales",
    tags=["Sales"]
)

# -------------------------
# Add Sale
# -------------------------
@router.post("/add")
def add_sale(sale: SalesCreate, db: Session = Depends(get_db)):

    total = sale.quantity * sale.price

    new_sale = Sales(
        product=sale.product,
        category=sale.category,
        quantity=sale.quantity,
        price=sale.price,
        total=total,
        sales_date=sale.sales_date
    )

    db.add(new_sale)
    db.commit()
    db.refresh(new_sale)

    return {
        "message": "Sale Added Successfully",
        "sale": new_sale.id
    }


# -------------------------
# Get All Sales
# -------------------------
@router.get("/all")
def get_sales(db: Session = Depends(get_db)):
    return db.query(Sales).all()


# -------------------------
# Get Single Sale
# -------------------------
@router.get("/{id}")
def get_sale(id: int, db: Session = Depends(get_db)):

    sale = db.query(Sales).filter(Sales.id == id).first()

    if not sale:
        raise HTTPException(status_code=404, detail="Sale Not Found")

    return sale


# -------------------------
# Update Sale
# -------------------------
@router.put("/update/{id}")
def update_sale(id: int, data: SalesCreate, db: Session = Depends(get_db)):

    sale = db.query(Sales).filter(Sales.id == id).first()

    if not sale:
        raise HTTPException(status_code=404, detail="Sale Not Found")

    sale.product = data.product
    sale.category = data.category
    sale.quantity = data.quantity
    sale.price = data.price
    sale.total = data.quantity * data.price
    sale.sales_date = data.sales_date

    db.commit()

    return {"message": "Updated Successfully"}


# -------------------------
# Delete Sale
# -------------------------
@router.delete("/delete/{id}")
def delete_sale(id: int, db: Session = Depends(get_db)):

    sale = db.query(Sales).filter(Sales.id == id).first()

    if not sale:
        raise HTTPException(status_code=404, detail="Sale Not Found")

    db.delete(sale)
    db.commit()

    return {"message": "Deleted Successfully"}

@router.post("/upload")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    df = pd.read_csv(file.file)

    count = 0

    for _, row in df.iterrows():

        sale = Sales(
            product=row["product"],
            category=row["category"],
            quantity=int(row["quantity"]),
            price=float(row["price"]),
            total=float(row["quantity"]) * float(row["price"]),
            sales_date=pd.to_datetime(row["sales_date"]).date()
        )

        db.add(sale)
        count += 1

    db.commit()

    return {
        "message": f"{count} records uploaded successfully"
    }