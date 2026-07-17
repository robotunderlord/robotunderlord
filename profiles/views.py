"""Views for member profiles and self-registration."""

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import RegisterForm


@login_required
def my_profile(request):
    """Render the logged-in user's own profile page."""
    return render(request, 'profiles/profile.html', {'profile': request.user.profile})


def auth_check(request):
    """Return 200 if the request is authenticated, else 401 (auth probe endpoint)."""
    if request.user.is_authenticated:
        return HttpResponse(status=200)
    return HttpResponse(status=401)


class RegisterView(CreateView):
    """Create a new user account and log them straight in on success."""

    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        """Persist the new user, then authenticate the session as that user."""
        response = super().form_valid(form)
        login(self.request, self.object)
        return response
