from django.db import models
from django.utils import timezone


class ScheduledAction(models.Model):
    name = models.CharField(max_length=100)
    endpoint = models.CharField(
        max_length=255,
        help_text="API path relative to the Loggy3 API URL.",
    )
    method = models.CharField(
        max_length=10,
        choices=[("GET", "GET"), ("POST", "POST")],
        default="POST",
    )
    payload = models.JSONField(default=dict, blank=True)
    interval_minutes = models.PositiveIntegerField(default=60)
    enabled = models.BooleanField(default=False)
    next_run = models.DateTimeField(default=timezone.now)
    last_run = models.DateTimeField(null=True, blank=True)
    last_status = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["next_run", "name"]

    def __str__(self):
        return self.name


class ActionResult(models.Model):
    action = models.ForeignKey(
        ScheduledAction,
        on_delete=models.CASCADE,
        related_name="results",
    )
    started_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20)
    status_code = models.PositiveIntegerField(null=True, blank=True)
    response = models.TextField(blank=True)

    class Meta:
        ordering = ["-started_at"]
