"""Django admin registration for the portfolio content models."""

from django.contrib import admin

from .models import Episode, Link, Offering, Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin config for salvage-project cards."""

    list_display = ('title', 'icon', 'status', 'published', 'order')
    list_editable = ('status', 'published', 'order')
    list_filter = ('published',)


@admin.register(Link)
class LinkAdmin(admin.ModelAdmin):
    """Admin config for public/internal links."""

    list_display = ('label', 'url', 'visibility', 'order')
    list_editable = ('visibility', 'order')
    list_filter = ('visibility',)


@admin.register(Episode)
class EpisodeAdmin(admin.ModelAdmin):
    """Admin config for the 'Now Filming' episode feature."""

    list_display = ('title', 'status', 'is_current', 'order')
    list_editable = ('status', 'is_current', 'order')


@admin.register(Offering)
class OfferingAdmin(admin.ModelAdmin):
    """Admin config for offerings."""

    list_display = ('title', 'status', 'published', 'order')
    list_editable = ('status', 'published', 'order')
