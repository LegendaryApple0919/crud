"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from myapp import views
from django.contrib.auth import views as auth_views
    
urlpatterns = [
    path('', views.login, name='login'),
    path('base/', views.home, name='base'),
    path('blog/read/<int:id>/', views.read, name='read'),
    path('blog/append/<int:id>/', views.append, name='append'),
    path('blog/delete/<int:id>/', views.delete, name='delete'),
    path('login/',views.log_in,name='login'),
    path('register/',views.register,name='register'),
    path('guest-login/', views.guest_login, name='guest_login'),
    path('logout/',views.log_out,name='logout'),
    ]
