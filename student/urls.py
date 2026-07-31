from django.urls import path
from student.views import studentview

app_name = "student"

urlpatterns = [
    path('', studentview, name="student"),
]