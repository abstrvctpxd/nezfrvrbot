from django.shortcuts import render

from .models import ActionResult, ScheduledAction


def home(request):
    actions = ScheduledAction.objects.all()
    recent_results = ActionResult.objects.select_related("action")[:20]
    return render(
        request,
        "bot/home.html",
        {
            "actions": actions,
            "recent_results": recent_results,
        },
    )
