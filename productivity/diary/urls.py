from django.urls import path
from . import views

app_name = "diary"

urlpatterns = [
    path("",          views.home,    name="home"),
    path("submit/",   views.submit,  name="submit"),
    path("history/",  views.history, name="history"),
    path("delete/<int:entry_id>/", views.delete, name="delete"),
]