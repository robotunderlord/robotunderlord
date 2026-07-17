"""Root URL configuration for the sandbox project."""

from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.http import HttpResponse
from django.urls import include, path


def healthcheck(request):
    """Plain 200 for the container/k8s liveness probe — HEAD /healthcheck.html."""
    return HttpResponse('OK', content_type='text/plain')


urlpatterns = [
    path('healthcheck.html', healthcheck, name='healthcheck'),
    path('admin/', admin.site.urls),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('profile/', include('profiles.urls')),
    path('', include('portfolio.urls')),
]
