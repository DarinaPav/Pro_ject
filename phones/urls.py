# phones/urls.py
from django.urls import path
from . import views

app_name = 'phones'

urlpatterns = [
    path('', views.catalog, name='catalog'),
    path('<slug:slug>/', views.phone_detail, name='phone_detail'),
]