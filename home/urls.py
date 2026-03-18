
from django.urls import path
from . import views
from .views import ContactView
urlpatterns = [

    path('home', views.home, name='home'),  # homepage
    path('about/', views.about, name='about'),  # about page
    path('login/', views.login),
    path('html_page/',views.index_html),
    path('class_html/', ContactView.as_view(), name='get'),
]

