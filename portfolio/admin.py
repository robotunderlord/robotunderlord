from django.contrib import admin

from .models import Episode, Link, Offering, Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'status', 'published', 'order')
    list_editable = ('status', 'published', 'order')
    list_filter = ('published',)


@admin.register(Link)
class LinkAdmin(admin.ModelAdmin):
    list_display = ('label', 'url', 'visibility', 'order')
    list_editable = ('visibility', 'order')
    list_filter = ('visibility',)


@admin.register(Episode)
class EpisodeAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'is_current', 'order')
    list_editable = ('status', 'is_current', 'order')


@admin.register(Offering)
class OfferingAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'published', 'order')
    list_editable = ('status', 'published', 'order')
