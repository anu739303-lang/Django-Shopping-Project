from django.urls import path

from . import views

urlpatterns = [
    path('', views.home_page),
    path('clothing_page/', views.clothing_page),
    path('brand_page/', views.brand_page),
]