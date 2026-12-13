import threading
from django.db import close_old_connections
from .classifier import classify_ticket
from .models import Ticket

def _run(ticket_id):
    try:
        ticket = Ticket.objects.get(id=ticket_id)
        category, urgency, summary = classify_ticket(ticket.title, ticket.description)
        ticket.category = category
        ticket.urgency = urgency
        ticket.ai_summary = summary
        ticket.status = "done"
        ticket.save()
    except Exception as e:
        print("Background task failed:", e)
        Ticket.objects.filter(id=ticket_id).update(status="failed")
    finally:
        close_old_connections()

def classify_in_background(ticket_id):
    threading.Thread(target=_run, args=(ticket_id,), daemon=True).start()