from django.contrib import admin

from .models import ActionResult, ScheduledAction


@admin.register(ScheduledAction)
class ScheduledActionAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "method",
        "endpoint",
        "enabled",
        "next_run",
        "last_status",
    )
    list_filter = ("enabled", "method", "last_status")
    search_fields = ("name", "endpoint")


@admin.register(ActionResult)
class ActionResultAdmin(admin.ModelAdmin):
    list_display = ("action", "status", "status_code", "started_at")
    list_filter = ("status",)
