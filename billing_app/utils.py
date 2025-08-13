from django.template.loader import get_template
from xhtml2pdf import pisa
from io import BytesIO
from threading import Thread
from django.conf import settings
from django.core.mail import EmailMessage


def render_to_pdf(template_src, context_dict={}):
    template = get_template(template_src)
    html = template.render(context_dict)
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode("UTF-8")), result)
    if not pdf.err:
        return result.getvalue()
    return None

def send_invoice_async(subject, message, recipient, pdf_bytes, filename="invoice.pdf"):
    def _send():
        try:
            from_email = settings.DEFAULT_FROM_EMAIL
            email = EmailMessage(
                subject=subject,
                body=message,
                from_email=from_email,
                to=[recipient]
            )
            email.attach(filename, pdf_bytes, 'application/pdf')
            email.send()
            print(f" Email sent to {recipient}")
        except Exception as e:
            print(f" Email sending failed: {e.args}")
    Thread(target=_send, daemon=True).start()
    

def calculate_balance_denominations(balance):
    denominations = [500, 100, 50, 20, 10, 5, 2, 1]
    result = {}
    for denom in denominations:
        count = balance // denom
        if count > 0:
            result[denom] = count
            balance = balance % denom
    return result