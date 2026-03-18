from django.shortcuts import render
from django.views import View
# Create your views here.
# Class  Based view

class ContactView(View):

    def list(self, request):
        return render(request, "list.html")