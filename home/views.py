
from django.views import View

# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return HttpResponse("Hello! This is my first Django page 🚀")

def login(request):
    return HttpResponse("hello login page")

def index_html(request):
    return render(request, 'home/index.html')

def home(request):
    return render(request, 'home/index.html')

def about(request):
    return render(request, 'home/about.html')

# Class  Based view

class ContactView(View):

    def get(self, request):
        return render(request, "home/navbar.html")

