"""Конфигурация URL приложения users."""
from django.urls import path

from .views import (
    UserCreateView,
    UserDetailView,
    UserEditView,
    UserListView,
    UserLoginView,
    UserLogoutView,
    UserPasswordChangeView,
)

app_name = 'users'

urlpatterns = [
    path('<int:pk>/', UserDetailView.as_view(), name='user-detail'),
    path('register/', UserCreateView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    path('<int:pk>/edit-profile/',
         UserEditView.as_view(), name='edit-profile'),
    path('list/', UserListView.as_view(), name='users-list'),
    path('change-password/',
         UserPasswordChangeView.as_view(), name='change-password'),
]
