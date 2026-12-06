"""Конфигурация URL приложения projects."""
from django.urls import path

from .views import (
    ProjectCompleteView,
    ProjectCreateUpdateView,
    ProjectDetailView,
    ProjectFavoriteListView,
    ProjectListView,
    ToggleFavoriteView,
    ToggleParticipateView,
)

app_name = 'projects'

urlpatterns = [
    path('list/', ProjectListView.as_view(), name='projects_list'),
    path('<int:pk>/toggle-favorite/',
         ToggleFavoriteView.as_view(), name='toggle-favorite'),
    path('<int:pk>/', ProjectDetailView.as_view(), name='project-detail'),
    path('<int:pk>/complete/', ProjectCompleteView.as_view(), name='complete'),
    path('<int:pk>/toggle-participate/',
         ToggleParticipateView.as_view(), name='toggle-participate'),
    path('create-project/',
         ProjectCreateUpdateView.as_view(), name='create-project'),
    path('<int:pk>/edit/',
         ProjectCreateUpdateView.as_view(), name='edit-project'),
    path('favorites/',
         ProjectFavoriteListView.as_view(), name='favorite-projects-list'),
]
