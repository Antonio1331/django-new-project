from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="sport_home"),
    path('about/', views.about, name="sport_about"),
    path('contact/', views.contact, name="sport_contact"),
]
