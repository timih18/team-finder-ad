"""Конфигурация URL проекта team_finder."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic.base import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('projects/', include('projects.urls')),
    path('users/', include('users.urls')),
    path('', RedirectView.as_view(pattern_name='projects:projects_list')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
