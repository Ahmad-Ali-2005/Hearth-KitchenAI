"""hearth_project URL Configuration"""
from django.contrib import admin
from django.urls import path, include
from users.views import profile_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('users.urls')),
    path('api/profile/', profile_view, name='profile'),
    path('api/', include('recipes.urls')),
]
