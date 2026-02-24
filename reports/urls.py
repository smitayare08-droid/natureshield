from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('report/', views.report_animal, name='report_animal'),
    path('animals/', views.animal_list, name='animal_list'),
]
