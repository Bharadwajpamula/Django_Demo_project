
from django.http import HttpResponse
from django.http import JsonResponse
from django.shortcuts import render

def aboutPage(request):
    return HttpResponse("this is About page!")

def ourServices(request):
    items = {"IT":"Web dev",
             "non-IT":"Customer support"}
    return JsonResponse(items)

def demohtml(request):
    return render(request,"index.html")