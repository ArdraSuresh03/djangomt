from django.contrib import admin
from django.urls import path, include
from bookmarks import views

urlpatterns = [
    path('',views.signup_page,name='signup'),
    path('login/',views.login_page,name='login'),


    path('home', views.home, name='home'),
    path('edit/<int:id>/', views.edit_bookmark, name='edit'),
    path('delete/<int:id>/', views.delete_bookmark, name='delete'),
]
