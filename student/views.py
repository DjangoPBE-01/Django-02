from django.shortcuts import render
from home.models import Student
# Create your views here.

def studentview(request):
    # students = Student.objects.all()
    students = Student.objects.filter(is_active=True)
    count = Student.objects.filter(is_active=True).count()
    first_student = Student.objects.first()
    last_student = Student.objects.last()
    print(students, "################")
    if request.method == "GET":
        context = {
            "students":students,
            "count_students": count,
            "first":first_student,
            "last": last_student
        }
    return render (request=request, template_name="student.html", context=context)
