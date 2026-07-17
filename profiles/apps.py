"""App config for the profiles (member accounts) application."""

from django.apps import AppConfig


class ProfilesConfig(AppConfig):
    """Django app config for the profiles app."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'profiles'

    def ready(self):
        """Import models on startup so the post_save signal handler registers."""
        import profiles.models  # noqa: F401 - registers the post_save signal
