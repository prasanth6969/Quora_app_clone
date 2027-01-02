from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def greet(request):
    return HttpResponse("<h1>welcome to Quora_clone !</h1>")
