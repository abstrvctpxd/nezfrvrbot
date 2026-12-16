from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import ScheduledAction


class PrototypeTests(TestCase):
    def test_home_page_lists_actions(self):
        ScheduledAction.objects.create(
            name="Check earnings",
            endpoint="earnings/status",
            next_run=timezone.now(),
        )

        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Check earnings")
