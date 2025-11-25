from django.urls import path
from .views import *
urlpatterns = [
    path('', home, name='home'),
    path('book/<int:id>/', book_flight, name='book_flight'),
    path('bookings/', my_bookings, name='my_bookings'),
    path('update/<int:booking_id>/', update_booking, name='update_booking'),
    path("cancel/<int:booking_id>/", cancel_booking, name="cancel_booking"),
    path('history/', history, name='history'),
    path('profile/', profile, name='profile'),
    path('login/',login,name='login'),
]
