from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.homePage, name='index'),
    path('aboutUs', views.aboutUs, name='aboutUs'),
    path('service', views.service, name='service'),
    path('contactUs', views.contactUs, name='contactUs'),
    path('Simple', views.SI, name='simpleInterest'), 
    # path name(any name), function name and path name in jinja of index.html
]
