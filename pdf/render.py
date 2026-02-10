#
#
#
from io import BytesIO
from reportlab.pdfgen import canvas

def render_care_plan_pdf(plan):
    buf = BytesIO()
    c = canvas.Canvas(buf)
    c.drawString(50, 800, "個別支援計画書（確定）")
    c.drawString(50, 770, f"利用者: {plan.service_user.full_name}")
    c.showPage()
    c.save()
    return buf.getvalue()
