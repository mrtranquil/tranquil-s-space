from django.shortcuts import render, redirect,get_list_or_404
from .models import Task,Bullets
from datetime import date, timedelta
from django.http import HttpResponse
from collections import defaultdict
from activity.models import Activity,Submission


def home(request):



    carry_forward_logic()
    todaytasks = Task.objects.filter(planned_date=date.today())
    tomorrowtasks=Task.objects.filter(planned_date=date.today()+timedelta(days=1))
    dayaftertomorrowtasks=Task.objects.filter(planned_date=date.today()+timedelta(days=2))
    remaining_tasks_count = Task.objects.filter(planned_date=date.today(),completed_status=False,carry_forward_status=True).count()
    today_completed_tasks_count = Task.objects.filter(planned_date=date.today(),completed_status=True).count()
    tomorrow_completed_tasks_count = Task.objects.filter(planned_date=date.today()+timedelta(days=1),completed_status=True).count()
    dayaftertomorrow_completed_tasks_count = Task.objects.filter(planned_date=date.today()+timedelta(days=2),completed_status=True).count()
    total_completed_tasks_count=Task.objects.filter(completed_status=True).count() 
    today_progress_percentage=(int((today_completed_tasks_count/todaytasks.count())*100)) if todaytasks.count() > 0 else 0
    tomorrow_progress_percentage=(int((tomorrow_completed_tasks_count/tomorrowtasks.count())*100)) if tomorrowtasks.count() > 0 else 0
    dayaftertomorrow_progress_percentage=(int((dayaftertomorrow_completed_tasks_count/dayaftertomorrowtasks.count())*100)) if dayaftertomorrowtasks.count() > 0 else 0
    today_carried_forward_tasks_count=Task.objects.filter(carry_forward_status=True,planned_date=date.today()).count()
 
    

    return render(request, "todo.html",
                  {"todayprogress":today_progress_percentage,
                   "tomorrowprogress":tomorrow_progress_percentage,
                   "dayaftertomorrowprogress":dayaftertomorrow_progress_percentage,
                   "totalcompletedtasks":total_completed_tasks_count,
                   "todaycompletedtaskscount":today_completed_tasks_count,
                   "tomorrowcompletedtaskscount":tomorrow_completed_tasks_count,
                   "dayaftertomorrowcompletedtaskscount":dayaftertomorrow_completed_tasks_count,
                   "delayedtaskscount":remaining_tasks_count,
                   "todaytasksbydate":todaytasks,
                   "tomorrowtasksbydate":tomorrowtasks,
                   "dayaftertomorrowtasksbydate":dayaftertomorrowtasks,
                   "todaycarriedcount":today_carried_forward_tasks_count,

                  
                   })


def historyaddbullet(request, task_id):
    if request.method == "POST":
        text = request.POST.get("bullet_text")

        if text: 
            task = Task.objects.get(id=task_id)
            Bullets.objects.create(task=task, text=text)

    return redirect("todo:history")

def addbullet(request, task_id):
    if request.method == "POST":
        text = request.POST.get("bullet_text")

        if text: 
            task = Task.objects.get(id=task_id)
            Bullets.objects.create(task=task, text=text)

    return redirect("todo:home")
def deletebullet(request,bullet_id):
    
    Bullets.objects.filter(id=bullet_id).delete()
    return redirect("todo:home")

def deletehistorybullet(request,bullet_id):
    
    Bullets.objects.filter(id=bullet_id).delete()
    return redirect("todo:history")



from collections import defaultdict
from datetime import date

def history(request):
    today = date.today()

    tasks = Task.objects.filter(
        planned_date__lte=today
    ).order_by('-planned_date')

    grouped_tasks = defaultdict(lambda: {
        "tasks": [],
        "total": 0,
        "completed": 0,
        "carried": 0,
        "pending": 0,
        "progress": 0
    })

    for task in tasks:
        if task.completed_status and task.completed_at:
            day = task.completed_at
        else:
            day = task.planned_date

        grouped_tasks[day]["tasks"].append(task)
        grouped_tasks[day]["total"] += 1

        if task.completed_status:
            grouped_tasks[day]["completed"] += 1

        if task.carry_forward_status:
            grouped_tasks[day]["carried"] += 1

    for day in grouped_tasks:
        total = grouped_tasks[day]["total"]
        completed = grouped_tasks[day]["completed"]

        grouped_tasks[day]["pending"] = total - completed
        grouped_tasks[day]["progress"] = int((completed / total) * 100) if total > 0 else 0

    totaltaskscount = Task.objects.count()
    totalcompletedtaskscount = Task.objects.filter(completed_status=True).count()

    return render(request, "todohistory.html", {
        "historytasks": dict(grouped_tasks),
        "totaltaskscount": totaltaskscount,
        "totalcompletedtaskscount": totalcompletedtaskscount,
    })





def delete_task(request,task_id):
    task=get_list_or_404(Task,id=task_id)[0]
    task.delete()
    return redirect("todo:home")

def delete_task_history(request,task_id):
    task=get_list_or_404(Task,id=task_id)[0]
    task.delete()
    return redirect("todo:history")

def complete_task(request,task_id):
    print(task_id)
    task=get_list_or_404(Task,id=task_id)[0]
    task.completed_status=True
    task.completed_at=date.today()
    task.save()
    activity,created=Activity.objects.get_or_create(date=date.today())
    activity.points+=1
    activity.save()
    Submission.objects.create(
        submission_type = 'task',
        ref_id          = task.id,
        title           = task.title,
    )
    return redirect("todo:home")




def carry_forward_logic():
    remainingtask=Task.objects.filter(planned_date__lt=date.today(),completed_status=False)
    for task in remainingtask:
        task.carry_forward_status=True
        task.carry_forward_from=task.planned_date
        task.planned_date=date.today()
        task.save()
def get_next_available_date():

    check_date = date.today()

    while True:

        task_count = Task.objects.filter(planned_date=check_date).count()

        if task_count < 2:
            return check_date

        check_date = check_date + timedelta(days=1)


def add_task(request):

    if request.method == "POST":

        tasktitle = request.POST.get("tasktitle")
        
        taskmode=request.POST.get("taskmode")
        if taskmode=="queued":
            taskdate=get_next_available_date()
        else:
            taskdate = request.POST.get("taskplandate")

        Task.objects.create(title=tasktitle,planned_date=taskdate,original_planned_date=taskdate)
 


       

    return redirect("todo:home")