"""Конфигурация представлений приложения users."""
from django.contrib.auth import get_user_model, login
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth. mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from projects.models import Project

from .forms import UserChangeForm, UserCreationForm

User = get_user_model()


# Create your views here.
class UserCreateView(CreateView):
    """Представление для создания пользователя."""

    model = User
    form_class = UserCreationForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('projects:projects_list')

    def form_valid(self, form):
        """Автоматическая авторизация после регистрации."""
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class UserLoginView(LoginView):
    """Представление для авторизации пользователя."""

    template_name = 'users/login.html'
    next_page = reverse_lazy('projects:projects_list')


class UserLogoutView(LogoutView):
    """Представление для выхода из аккаунта."""

    next_page = reverse_lazy('projects:projects_list')


class UserDetailView(DetailView):
    """Представление для отображения детальной информации о пользователе."""

    model = User
    template_name = 'users/user-details.html'
    context_object_name = 'user'

    def get_queryset(self):
        """Оптимизация загрузки."""
        queryset = User.objects.prefetch_related('owned_projects')
        return queryset


class UserEditView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """Представление для изменения пользователя."""

    model = User
    form_class = UserChangeForm
    template_name = 'users/edit_profile.html'
    context_object_name = 'form'

    def get_success_url(self):
        """Перенаправление на страницу профиля."""
        return reverse(
            'users:user-detail', kwargs={'pk': self.request.user.id}
        )

    def test_func(self):
        """Проверка пользователя на возможность редактирования профиля."""
        return self.request.user == self.get_object()


class UserListView(ListView):
    """Представление для отображения списка пользователей."""

    model = User
    template_name = 'users/participants.html'
    paginate_by = 12
    context_object_name = 'participants'

    def get_queryset(self):
        """Добавление фильтров."""
        queryset = User.objects.order_by('-id')
        self.active_filter = None

        user = self.request.user
        filter = self.request.GET.get('filter')

        if not user.is_authenticated:
            return queryset

        filters = {
            'owners-of-favorite-projects': user.favorites.values_list(
                'owner_id', flat=True
            ),
            'owners-of-participating-projects': Project.objects.filter(
                participants=user
            ).values_list('owner_id', flat=True),
            'interested-in-my-projects': Project.objects.filter(
                owner=user
            ).values_list('interested_users__id', flat=True),
            'participants-of-my-projects': Project.objects.filter(
                owner=user
            ).values_list('participants__id', flat=True),
        }

        if filter in filters:
            queryset = queryset.filter(id__in=filters[filter])
            self.active_filter = filter

        return queryset.distinct()

    def get_context_data(self, **kwargs):
        """Добалвение в контекст шаблона фильтра."""
        context = super().get_context_data(**kwargs)
        context['active_filter'] = self.active_filter
        return context


class UserPasswordChangeView(PasswordChangeView):
    """Представление для смены пароля."""

    model = User
    form_class = PasswordChangeForm
    template_name = 'users/change_password.html'

    def get_success_url(self):
        """Перенаправление на страницу пользователя."""
        return reverse(
            'users:user-detail', kwargs={'pk': self.request.user.id}
        )
