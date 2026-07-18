from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import users, sales
from app.routers import analytics
from app.routers import forecast
from app.routers import report


Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Sales Forecasting API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(sales.router)
app.include_router(analytics.router)
app.include_router(forecast.router)
app.include_router(report.router)


@app.get("/")
def home():
    return {"message": "AI Sales Forecasting API Running Successfully"}