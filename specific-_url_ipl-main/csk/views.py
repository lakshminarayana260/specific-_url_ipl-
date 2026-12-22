from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def  captain(request):
    return HttpResponse("<h1>hi every one </h1>")

def vicecaptain(request):
    return HttpResponse("<h1>jadeja is vice president</h1>")