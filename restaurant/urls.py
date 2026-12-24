from django.urls import path
from .views import protected_view, login_view, booking_list

urlpatterns = [
    path('protected/', protected_view, name='protected'),
    path('login/', login_view, name='login'),
    path('bookings/', booking_list, name='bookings'),
]