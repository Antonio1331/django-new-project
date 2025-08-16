from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
# Create your views here.


def home(request: HttpRequest):
    return HttpResponse("<h2>Sport olamiga xush kelibsiz</h2>")

def about(request: HttpRequest):
    return HttpResponse("Bu sahifada <b>sport yangiliklari</b> va loyihamiz haqida ma'lumot olasiz.")

def contact(request: HttpRequest):
    return HttpResponse(
        "<a href='sport.uz@gmail.com'>Email orqali bog‘lanish</a><br>"
        "<a href='https://t.me/sport_channel'>Telegram kanal</a><br>"
        "<a href='https://sport.uz'>Rasmiy sayt</a>"
    )
