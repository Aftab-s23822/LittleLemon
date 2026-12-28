from django.urls import path
from .views import protected_view, login_view, booking_list
from . import views
from rest_framework.authtoken.views import obtain_auth_token


urlpatterns = [
    path('api-token-auth/',obtain_auth_token),
    path('menu/', views.MenuItemsView.as_view(), name='menu-items'),
    path('menu/<int:pk>/', views.SingleMenuItemView.as_view(), name='single-menu-item'),
    path('protected/', protected_view, name='protected'),
    path('login/', login_view, name='login'),
    path('bookings/', booking_list, name='bookings'),
    path('', views.index, name='index'),
]