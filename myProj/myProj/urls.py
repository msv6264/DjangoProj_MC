from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("", include("demoApp.urls")),
    path('admin/', admin.site.urls),
]
