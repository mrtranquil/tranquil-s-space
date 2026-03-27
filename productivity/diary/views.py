from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from datetime import date
from .models import DiaryEntry
from activity.models import Activity, Submission


def home(request):
    today_entry  = DiaryEntry.objects.filter(date=date.today()).first()
    total_entries = DiaryEntry.objects.count()
    return render(request, "diary.html", {
        "today_entry":   today_entry,
        "total_entries": total_entries,
    })


def submit(request):
    if request.method == "POST":
        content = request.POST.get("content", "").strip()
        if not content:
            return redirect("diary:home")

        # prevent duplicate for today
        if DiaryEntry.objects.filter(date=date.today()).exists():
            return redirect("diary:home")

        word_count = len(content.split())
        entry = DiaryEntry.objects.create(
            date       = date.today(),
            content    = content,
            word_count = word_count,
        )

        # +1 point to Activity for today
        activity, _ = Activity.objects.get_or_create(date=date.today())
        activity.points = min(activity.points + 1, 5)
        activity.save()

        # record Submission
        Submission.objects.create(
            submission_type = "diary",
            ref_id          = entry.id,
            title           = f"Diary entry — {date.today()}",
        )

    return redirect("diary:home")


def history(request):
    entries       = DiaryEntry.objects.all().order_by("-date")
    total_entries = entries.count()
    total_words   = sum(e.word_count for e in entries)
    return render(request, "diary_history.html", {
        "entries":       entries,
        "total_entries": total_entries,
        "total_words":   total_words,
    })


def delete(request, entry_id):
    if request.method == "POST":
        entry = get_object_or_404(DiaryEntry, id=entry_id)
        entry.delete()
    return redirect("diary:history")