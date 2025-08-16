from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
# Create your views here.

def home(request: HttpRequest):
    return HttpResponse("<h2>Blogga xush kelibsiz</h2>")

def about(request: HttpRequest):
    return HttpResponse("Bu <b>blog</b> haqida sahifa")

def contact(request: HttpRequest):
    return HttpResponse("<a href='muhammadrasulaxmedov@gmail.com'>Blog bilan bog‘lanish</a>")