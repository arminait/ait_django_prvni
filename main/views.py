from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("here's the text of the web page")

def index2(request):
    ##return HttpResponse("best website ever")
    return render(request, "main/index.html")