from django.shortcuts import render
import random
from .models import Student
# Create your views here.

def homeview(request):
    return render (request, 'index.html')


def randomson(request):
    number = random.randint(1, 100)  # 1 dan 100 gacha tasodifiy son
    context = {
        "number": number,
        "text": "Salom Jamshidbek 😎"
    }
    return render (request, template_name="random.html", context = context)

