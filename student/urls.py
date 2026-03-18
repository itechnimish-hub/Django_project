
from django.urls import path
from . import views

urlpatterns = [

    path('home', views.home, name='home'),  # homepage
    path('class_html/', Formview.as_view(), name='get'),
]

