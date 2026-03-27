from django.shortcuts import render, redirect
from datetime import date
from .models import Activity, Submission


def home(request):
    activitys      = Activity.objects.all()
    active_days    = Activity.objects.filter(points__gt=0).count()
    submissions    = Submission.objects.all().order_by('-submitted_at')[:50]

    # build heatmap dict  {"2026-03-16": 80, ...}
    heat_data = {}
    for act in activitys:
        key        = act.date.strftime("%Y-%m-%d")
        percentage = act.points * 20          # 1pt=20%, 5pt=100%
        heat_data[key] = percentage

    # ── BEST STREAK (computed in Python, stored in DB) ──
    sorted_keys = sorted(heat_data.keys())
    best  = 0
    cur   = 0
    prev  = None
    for k in sorted_keys:
        if heat_data[k] > 0:
            if prev:
                from datetime import datetime
                diff = (datetime.strptime(k, "%Y-%m-%d") - datetime.strptime(prev, "%Y-%m-%d")).days
                cur  = cur + 1 if diff == 1 else 1
            else:
                cur = 1
            if cur > best:
                best = cur
            prev = k
        else:
            cur  = 0
            prev = None

    return render(request, "activity.html", {
        'heatdata':    heat_data,
        'activedays':  active_days,
        'best_streak': best,
        'submissions': submissions,
    })