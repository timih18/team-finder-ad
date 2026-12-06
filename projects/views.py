"""Конфигурация представлений приложения projects."""
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views import View
from django.views.generic import DetailView, ListView, UpdateView

from .forms import ProjectForm
from .models import Project


# Create your views here.
class ProjectListView(ListView):
    """Представление для отображения списка проектов."""

    model = Project
    template_name = 'projects/project_list.html'
    paginate_by = 12
    context_object_name = 'projects'

    def get_queryset(self):
        """Оптимизация загрузки и сортировка."""
        return (
            Project.objects
            .select_related('owner')
            .prefetch_related('participants')
            .order_by('-created_at')
        )


class ToggleFavoriteView(LoginRequiredMixin, View):
    """Представление добавления проекта в избранное."""

    def post(self, request, pk):
        """Реализация добавления/удаления проекта из избранного."""
        project = get_object_or_404(Project, pk=pk)
        user = request.user

        if user.favorites.filter(pk=pk).exists():
            user.favorites.remove(project)
            return JsonResponse({
                'status': 'ok',
                'favorited': 'не избранный'
            })

        user.favorites.add(project)
        return JsonResponse({
            'status': 'ok',
            'favorited': "избранный"
        })


class ProjectDetailView(DetailView):
    """Представление для отображения детальной информации о проекте."""

    model = Project
    template_name = 'projects/project-details.html'
    context_object_name = 'project'

    def get_queryset(self):
        """Оптимизация загрузки."""
        return (
            Project
            .objects
            .select_related('owner')
            .prefetch_related('participants')
        )


class ProjectCompleteView(LoginRequiredMixin, UserPassesTestMixin, View):
    """Представление для завершения проекта."""

    def post(self, request, pk):
        """Реализация завершения проекта."""
        project = get_object_or_404(Project, pk=pk)
        project.status = 'closed'
        project.save()

        return JsonResponse({
            "status": "ok", "project_status": "closed"
        })

    def test_func(self):
        """Проверка автора и статуса проекта."""
        project = get_object_or_404(Project, pk=self.kwargs['pk'])
        return (
            project.owner_id == self.request.user.pk and
            project.status == 'open'
        )


class ToggleParticipateView(LoginRequiredMixin, View):
    """Представление для добавления участника в проект."""

    def post(self, request, pk):
        """Реализация добавления участника в проект."""
        project = get_object_or_404(Project, pk=pk)
        user = request.user

        if project.owner_id == user.pk or project.status == 'closed':
            return JsonResponse(
                {'status': 'error',
                 'message': 'Вы не может участвовать в данном проекте'},
                status=403,
            )

        if project.participants.filter(pk=user.pk).exists():
            project.participants.remove(user)
            participant = False
        else:
            project.participants.add(user)
            participant = True

        return JsonResponse({
            'status': 'ok',
            'participant': participant,
            'participants_count': project.participants.count(),
        })


class ProjectCreateUpdateView(LoginRequiredMixin, UpdateView):
    """Представление для создания/изменения проекта."""

    model = Project
    form_class = ProjectForm
    template_name = 'projects/create-project.html'

    def get_object(self, queryset=None):
        """
        Получение id проекта.

        Если None, создание, существует - изменение.
        """
        pk = self.kwargs.get(self.pk_url_kwarg)
        if pk is None:
            return None

        obj = super().get_object(queryset)
        if obj.owner != self.request.user:
            raise PermissionDenied
        return obj

    def get_context_data(self, **kwargs):
        """Добавление в контекст шаблона флага изменения."""
        context = super().get_context_data(**kwargs)
        context['is_edit'] = self.object is not None
        return context

    def get_success_url(self):
        """Перенаправление на страницу проекта."""
        return reverse(
            'projects:project-detail', kwargs={'pk': self.object.pk}
        )

    def form_valid(self, form):
        """Установка автора при создании проекта."""
        if self.object is None:
            form.instance.owner = self.request.user
        return super().form_valid(form)


class ProjectFavoriteListView(LoginRequiredMixin, ListView):
    """Представление для отображения избранных проектов."""

    model = Project
    template_name = 'projects/favorite_projects.html'
    paginate_by = 12
    context_object_name = 'projects'

    def get_queryset(self):
        """Оптимизация загрузки и сортировка."""
        return (
            self.request.user.favorites
            .select_related('owner')
            .prefetch_related('participants')
            .order_by('-created_at')
        )
