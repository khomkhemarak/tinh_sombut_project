from django.urls import path
from . import views

urlpatterns = [
    path('', views.trip_list, name='home'),
    path('register/', views.register, name='register'),
    path('book/<int:trip_id>/', views.book_trip, name='book_trip'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
]