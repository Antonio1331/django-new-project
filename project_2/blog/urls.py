from django.urls import path
from .views import home, about, contact

urlpatterns = [
    path('', home, name="blog_home"),
    path('about/', about, name="blog_about"),
    path('contact/', contact, name="blog_contact"),
]
