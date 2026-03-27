from django.urls import path
from . import views
app_name='todo'
urlpatterns = [
    path('',views.home,name="home"),
    path('addtask/',views.add_task,name="addtask"),
    path('completetask/<int:task_id>/',views.complete_task,name="completetask"),
    path('deletetask/<int:task_id>/',views.delete_task,name="delete"),
    path('history/',views.history,name='history'),
    path('addbullet/<int:task_id>/',views.addbullet,name="addbullet"),
    path('deletebullet/<int:bullet_id>/',views.deletebullet,name="deletebullet"),
    path('deletetaskhistory/<int:task_id>/',views.delete_task_history,name="deletetaskhistory"),
    path('historyaddbullet/<int:task_id>/',views.historyaddbullet,name='historyaddbullet'),
]