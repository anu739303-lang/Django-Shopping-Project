
from django.shortcuts import render

from django.http import HttpResponse
def home_page(request):
    return HttpResponse("<h1>this is our homepage:<h1>")

# Create your views here.
def about(request):
    return HttpResponse("<h1>name:<h1>"
                        "<h2>email.id:<h2>"
                        "<h3>contact number:<h3>")

def page(request):
    return HttpResponse("<h1>this is our home:<h1>")