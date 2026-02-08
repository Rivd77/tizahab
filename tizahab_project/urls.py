from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

def home(request):
    return render(request, "home.html")  

urlpatterns = [
    path("", include("users.urls")),                
    path("api/itinerary/", include("itinerary.urls")),  
    path("", home, name="home"),                     
    path("admin/", admin.site.urls),
]
