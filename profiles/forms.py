"""Forms for the profiles app."""

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):
    """User self-registration form (username + email)."""

    class Meta:
        """Form metadata."""

        model = User
        fields = ['username', 'email']
