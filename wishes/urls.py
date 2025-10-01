from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('wish/<int:pk>/', views.greeting, name='greeting'),
]