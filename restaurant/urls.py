from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from . import views
from .views import booking_list, login_view, protected_view

urlpatterns = [
    path('api-token-auth/', obtain_auth_token),
    path('menu/', views.MenuItemsView.as_view(), name='menu-items'),
    path('menu/<int:pk>/', views.SingleMenuItemView.as_view(), name='single-menu-item'),
    path('menu-page/', views.menu_page, name='menu-page'),
    path('about/', views.about, name='about'),
    path('book/', views.booking_page, name='book'),
    path('protected/', protected_view, name='protected'),
    path('login/', login_view, name='login'),
    path('bookings/', booking_list, name='bookings'),
    path('', views.index, name='index'),
]