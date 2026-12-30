from django.contrib import admin
from django.urls import path
from . import views
from tasks.views import edit_task

urlpatterns = [
    path('', views.home, name='home_url'),
    path('edit/<int:id>', views.edit_task, name="edit_url"),
    path('delete/<int:id>', views.delete_task, name="delete_url"),
    path('register/', views.register, name='register_url'),
    path('login/', views.user_login, name='login_url'),
    path('logout/', views.user_logout, name='logout_url'),
]