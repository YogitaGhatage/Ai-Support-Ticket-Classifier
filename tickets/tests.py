from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Ticket


class TicketTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create_user("alice", password="pass12345")
        self.bob = User.objects.create_user("bob", password="pass12345")

    def test_login_required(self):
        response = self.client.get(reverse("ticket_list"))
        self.assertEqual(response.status_code, 302)

    @patch("tickets.views.classify_in_background")
    def test_submit_creates_pending_ticket(self, mock_task):
        self.client.login(username="alice", password="pass12345")
        self.client.post(reverse("submit_ticket"), {"title": "Test", "description": "Help"})
        ticket = Ticket.objects.get()
        self.assertEqual(ticket.owner, self.alice)
        self.assertEqual(ticket.status, "pending")
        mock_task.assert_called_once_with(ticket.id)

    def test_user_sees_only_own_tickets(self):
        Ticket.objects.create(title="Mine", description="x", owner=self.alice)
        Ticket.objects.create(title="Theirs", description="x", owner=self.bob)
        self.client.login(username="alice", password="pass12345")
        response = self.client.get(reverse("ticket_list"))
        self.assertContains(response, "Mine")
        self.assertNotContains(response, "Theirs")

    def test_api_requires_login(self):
        response = self.client.get("/api/tickets/")
        self.assertIn(response.status_code, (401, 403))

    @patch("tickets.api_views.classify_in_background")
    def test_api_create_ticket(self, mock_task):
        self.client.login(username="alice", password="pass12345")
        response = self.client.post("/api/tickets/", {"title": "API", "description": "Hello"})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Ticket.objects.get().owner, self.alice)