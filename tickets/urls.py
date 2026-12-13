from django.urls import path
from . import views, api_views

urlpatterns = [
    path("", views.ticket_list, name="ticket_list"),
    path("submit/", views.submit_ticket, name="submit_ticket"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("signup/", views.signup, name="signup"),
    path("api/tickets/", api_views.TicketListCreateView.as_view(), name="api_tickets"),
    path("api/tickets/<int:pk>/", api_views.TicketDetailView.as_view(),name="api_ticket_detail"),
    path("api/stats/", api_views.StatsView.as_view(),name="api_stats"),
]