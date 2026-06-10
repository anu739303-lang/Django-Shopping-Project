from django.shortcuts import render

from django.http import HttpResponse
def home_page(request):
    return HttpResponse("<h1>this is our clothing homepage:<h1>")
def clothing_page(request):
    return HttpResponse("<h1>this is our clothing :<h1>")
# Create your views here.
def brand_page(request):
    return HttpResponse("<h1>this is our brand page:<h1>")