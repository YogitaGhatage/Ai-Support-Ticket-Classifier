from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Count
from django.shortcuts import render, redirect

from .forms import TicketForm
from .models import Ticket
from .tasks import classify_in_background


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("ticket_list")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})


@login_required
def submit_ticket(request):
    if request.method == "POST":
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.owner = request.user
            ticket.status = "pending"
            ticket.save()
            classify_in_background(ticket.id)
            return redirect("ticket_list")
    else:
        form = TicketForm()
    return render(request, "tickets/submit.html", {"form": form})


@login_required
def ticket_list(request):
    tickets = Ticket.objects.filter(owner=request.user).order_by("-created_at")
    has_pending = tickets.filter(status="pending").exists()
    return render(request, "tickets/list.html", {"tickets": tickets, "has_pending": has_pending})


@login_required
def dashboard(request):
    mine = Ticket.objects.filter(owner=request.user)
    done = mine.filter(status="done")
    category_names = dict(Ticket.CATEGORY_CHOICES)
    urgency_names = dict(Ticket.URGENCY_CHOICES)

    by_category = done.values("category").annotate(total=Count("id")).order_by("-total")
    by_urgency = done.values("urgency").annotate(total=Count("id"))

    context = {
        "total": mine.count(),
        "high_count": done.filter(urgency="high").count(),
        "chart_data": {
            "category_labels": [category_names.get(r["category"], "Other") for r in by_category],
            "category_values": [r["total"] for r in by_category],
            "urgency_labels": [urgency_names.get(r["urgency"], "Unknown") for r in by_urgency],
            "urgency_values": [r["total"] for r in by_urgency],
        },
    }
    return render(request, "tickets/dashboard.html", context)