from django.urls import path
from . import views

urlpatterns = [
    path("", views.job_list, name="job_list"),
    path("add/", views.job_add, name="job_add"),
    path("<int:pk>/", views.job_detail, name="job_detail"),
]