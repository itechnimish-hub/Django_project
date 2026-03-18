from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return HttpResponse("Hello! This is my first hghg 🚀")

def login(request):
    return HttpResponse("login page")
