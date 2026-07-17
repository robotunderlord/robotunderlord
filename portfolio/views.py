"""Views for the public robotunderlord.com hub page."""

from django.views.generic import TemplateView

from .models import Episode, Link, Offering, Project


class HomeView(TemplateView):
    """The one-page public hub.

    Internal links are added to the context ONLY for authenticated users, so they
    are never rendered into anonymous HTML.
    """

    template_name = 'portfolio/home.html'

    def get_context_data(self, **kwargs):
        """Build the page context, gating internal links behind authentication."""
        context = super().get_context_data(**kwargs)
        context['projects'] = Project.objects.filter(published=True)
        context['current_episode'] = Episode.objects.filter(is_current=True).first()
        context['offerings'] = Offering.objects.filter(published=True)
        context['public_links'] = Link.objects.filter(visibility=Link.PUBLIC)
        # SECURITY: only ever query/return internal links for a logged-in user.
        if self.request.user.is_authenticated:
            context['internal_links'] = Link.objects.filter(visibility=Link.INTERNAL)
        else:
            context['internal_links'] = None
        return context
