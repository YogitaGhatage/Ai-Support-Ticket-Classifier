from django.db.models import Count
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Ticket
from .serializers import TicketSerializer
from .tasks import classify_in_background

class TicketListCreateView(generics.ListCreateAPIView):
    serializer_class = TicketSerializer

    def get_queryset(self):
        return Ticket.objects.filter(owner=self.request.user).order_by("-created_at")

    def perform_create(self, serializer):
        ticket = serializer.save(owner=self.request.user, status="pending")
        classify_in_background(ticket.id)


class TicketDetailView(generics.RetrieveAPIView):
    serializer_class = TicketSerializer

    def get_queryset(self):
        return Ticket.objects.filter(owner=self.request.user)


class StatsView(APIView):
    def get(self, request):
        done = Ticket.objects.filter(owner=request.user, status="done")
        by_category = done.values("category").annotate(total=Count("id"))
        by_urgency = done.values("urgency").annotate(total=Count("id"))
        return Response({
            "total" : Ticket.objects.filter(owner=request.user).count(),
            "by_category" : {r["category"]: r["total"] for r in by_category},
            "by_urgency" : {r["urgency"]: r["total"] for r in by_urgency},
        })