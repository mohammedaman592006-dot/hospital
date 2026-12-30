from django.urls import path
from . import views

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='Home'),
    path('about/', views.about, name='About'),
    path('booking/', views.booking, name='Booking'),
    path('doctors/', views.doctors, name='Doctors'),
    path('contacts/', views.contacts, name='Contacts'),
    path('department/', views.department, name='Department'),
]