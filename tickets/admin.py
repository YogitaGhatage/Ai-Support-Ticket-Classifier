from django.contrib import admin
from .models import Ticket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "urgency", "created_at")
    list_filter = ("category", "urgency")
    search_fields = ("title", "description")

# Register your models here.
