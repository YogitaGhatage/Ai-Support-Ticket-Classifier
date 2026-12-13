from rest_framework import serializers
from .models import Ticket

class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = [
            "id", "title", "description", "category", "urgency", "ai_summary", "status", "created_at",
        ]
        read_only_fields = ["category", "urgency", "ai_summary", "status", "created_at"]