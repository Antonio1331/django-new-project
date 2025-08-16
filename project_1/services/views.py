from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
# Create your views here.

def home(requests: HttpRequest):
    return HttpResponse('<h2 align="center">Xush kelibsiz</h2>')

def about(requests: HttpRequest):
    return HttpResponse('Bu <b>Najot Talim</b> rasmiy kanallarini topishingiz mumkin')

def contact(requests: HttpRequest):
    return HttpResponse('<a href="https://t.me/najottalim" align="center">Telegram rasmiy kanal</a><br>'
                 '<a href="https://www.youtube.com/@najottalim"> YouTube kanal</a><br>'
                 '<a href="https://najottalim.uz/"> Sayt</a><br>'
                 '<a href="https://www.facebook.com/najottalim" Facebook</a><br>')