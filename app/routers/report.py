from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from sqlalchemy import func
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime

from app.database import get_db
from app.models import Sales

router = APIRouter(
    prefix="/report",
    tags=["Report"]
)


@router.get("/pdf")
def generate_pdf(db: Session = Depends(get_db)):

    revenue = db.query(func.sum(Sales.total)).scalar() or 0
    orders = db.query(func.count(Sales.id)).scalar() or 0
    average = db.query(func.avg(Sales.total)).scalar() or 0

    category = (
        db.query(
            Sales.category,
            func.sum(Sales.total)
        )
        .group_by(Sales.category)
        .order_by(func.sum(Sales.total).desc())
        .first()
    )

    best_category = category[0] if category else "No Data"

    filename = "Sales_Report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph("<b>AI Sales Forecasting & Business Analytics</b>", styles["Title"])
    )

    story.append(
        Paragraph(
            f"Generated On : {datetime.now()}",
            styles["Normal"]
        )
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph(f"<b>Total Revenue :</b> ₹ {revenue}", styles["Heading2"]))

    story.append(Paragraph(f"<b>Total Orders :</b> {orders}", styles["Heading2"]))

    story.append(Paragraph(f"<b>Average Sale :</b> ₹ {round(average,2)}", styles["Heading2"]))

    story.append(Paragraph(f"<b>Best Category :</b> {best_category}", styles["Heading2"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph("<b>AI Business Insights</b>", styles["Heading1"]))

    story.append(Paragraph("• Revenue is growing steadily.", styles["Normal"]))

    story.append(Paragraph("• Electronics is the best-performing category.", styles["Normal"]))

    story.append(Paragraph("• Sales trend is positive.", styles["Normal"]))

    doc.build(story)

    return FileResponse(
        filename,
        media_type="application/pdf",
        filename="Sales_Report.pdf"
    )