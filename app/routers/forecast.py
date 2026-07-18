from fastapi import APIRouter
from ml.predict import predict_sales

router = APIRouter(
    prefix="/forecast",
    tags=["Forecast"]
)

@router.get("/")
def forecast():
    return {
        "predicted_sales": predict_sales()
    }