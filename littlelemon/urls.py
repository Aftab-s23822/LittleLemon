from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='/restaurant/', permanent=False)),
    path('admin/', admin.site.urls),
    path('api/auth/', include('knox.urls')),
    path('api/', include('restaurant.urls')),
    path('restaurant/', include('restaurant.urls')),
]