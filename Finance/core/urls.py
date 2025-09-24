"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path
from dashboard.views import index
from bancos.views import index as bancos_index
from bancos.views import bancos_insert, bancos_edit

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('',index,  name='dashboard_index'),
    path('bancos/', bancos_index, name='bancos_index'),
    path('bancos/insert', bancos_insert, name='bancos_insert'),
    path('bancos/<int:id>/edit', bancos_edit, name='bancos_edit'),
]
