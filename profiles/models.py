"""Member profile model and the auto-create signal handler."""

from django.conf import settings
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    """A member's profile, one-to-one with the auth user."""

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True)
    steam_id = models.CharField(max_length=32, blank=True, help_text='SteamID64')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return the string representation."""
        return self.user.username


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_profile(sender, instance, created, **kwargs):
    """Create a Profile automatically whenever a new user is created."""
    if created:
        Profile.objects.create(user=instance)
