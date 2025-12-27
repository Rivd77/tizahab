from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

def home(request):
    return render(request, "home.html")  # Temporary home page

urlpatterns = [
    path("", include("users.urls")),   # Login page
    path("", home, name="home"),       # Default home (you can change it later)
    path("admin/", admin.site.urls),
]
