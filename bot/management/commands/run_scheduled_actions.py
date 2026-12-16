from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone
from datetime import timedelta

from bot.models import ActionResult, ScheduledAction
from bot.services import call_loggy3


class Command(BaseCommand):
    help = "Run enabled Loggy3 actions whose scheduled time has arrived"

    def handle(self, *args, **options):
        now = timezone.now()
        actions = ScheduledAction.objects.filter(enabled=True, next_run__lte=now)

        for action in actions:
            try:
                status_code, body = call_loggy3(action)
                status = "success" if 200 <= status_code < 300 else "failed"
                if len(body) > 10000:
                    body = body[:10000]
                ActionResult.objects.create(
                    action=action,
                    status=status,
                    status_code=status_code,
                    response=body,
                )
            except Exception as error:
                status = "error"
                status_code = None
                body = str(error)
                ActionResult.objects.create(
                    action=action,
                    status=status,
                    status_code=status_code,
                    response=body,
                )

            with transaction.atomic():
                action.last_run = now
                action.last_status = status
                action.next_run = now + timedelta(minutes=action.interval_minutes)
                action.save(
                    update_fields=["last_run", "last_status", "next_run"]
                )

        self.stdout.write(f"Processed {actions.count()} scheduled action(s).")
