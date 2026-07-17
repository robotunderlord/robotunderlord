"""Content models for the public robotunderlord.com hub."""

from django.db import models


class Project(models.Model):
    """A thing Eric built (or is building) out of salvage. Public-safe framing only."""

    title = models.CharField(max_length=200)
    codename = models.CharField(max_length=50, blank=True)
    icon = models.CharField(max_length=8, blank=True, help_text='An emoji for the card, e.g. 🛰️')
    hook = models.CharField(
        max_length=240, blank=True,
        help_text='One-line viewer-facing hook. What it is, plainly, no homelab jargon.')
    description = models.TextField(blank=True)
    salvage_note = models.CharField(
        max_length=120, blank=True,
        help_text='The price/salvage tag — e.g. "$30 USB radio", "$0, from the curb".')
    status = models.CharField(
        max_length=100, default='Active',
        help_text='Honest status chip — e.g. "built & running", "building", "idea".')
    published = models.BooleanField(
        default=True, help_text='Show on the public site. Uncheck to hide without deleting.')
    order = models.IntegerField(default=0)

    class Meta:
        """Model metadata."""

        ordering = ['order', 'title']

    def __str__(self):
        """Return the string representation."""
        return self.title


class Link(models.Model):
    """A link, gated by who's allowed to see it.

    public   = external, shown to everyone (GitHub, the channel, contact).
    internal = the services index — shown ONLY to authenticated users, and NEVER
               rendered into anonymous HTML. Internal links must point at
               *.int.robotunderlord.com hostnames, which only resolve on-LAN, so the
               LAN-only boundary holds even if a logged-in user is off-network.
    """

    PUBLIC = 'public'
    INTERNAL = 'internal'
    VISIBILITY_CHOICES = [
        (PUBLIC, 'Public / external — shown to everyone'),
        (INTERNAL, 'Internal — only shown to logged-in users (.int host, LAN-only)'),
    ]

    label = models.CharField(max_length=100)
    url = models.URLField()
    description = models.CharField(max_length=200, blank=True, help_text='Short note for the services index.')
    visibility = models.CharField(
        max_length=10, choices=VISIBILITY_CHOICES, default=PUBLIC,
        help_text='public = external, always shown. internal = logged-in only; '
                  'use a .int.robotunderlord.com hostname (LAN-only) — never a raw IP.')
    order = models.IntegerField(default=0)

    class Meta:
        """Model metadata."""

        ordering = ['order', 'label']

    def __str__(self):
        """Return the string representation."""
        return self.label

    @property
    def is_public(self):
        """Whether this link is externally visible to everyone."""
        return self.visibility == self.PUBLIC


class Episode(models.Model):
    """The 'Now Filming' feature block — one current episode at a time."""

    FILMING = 'filming'
    LATEST = 'latest'
    PLANNED = 'planned'
    STATUS_CHOICES = [
        (FILMING, 'Now filming'),
        (LATEST, 'Latest — shipped'),
        (PLANNED, 'Planned'),
    ]

    title = models.CharField(max_length=200)
    logline = models.TextField(blank=True)
    tease = models.CharField(max_length=240, blank=True, help_text='One line on what comes next.')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=FILMING)
    is_current = models.BooleanField(default=False, help_text='The one episode shown in the Now Filming slot.')
    order = models.IntegerField(default=0)

    class Meta:
        """Model metadata."""

        ordering = ['order', 'title']

    def __str__(self):
        """Return the string representation."""
        return self.title


class Offering(models.Model):
    """What Eric offers — kept honest. Only 'available' means real-and-live."""

    IDEA = 'idea'
    BUILDING = 'building'
    AVAILABLE = 'available'
    STATUS_CHOICES = [
        (IDEA, 'idea'),
        (BUILDING, 'building'),
        (AVAILABLE, 'available'),
    ]

    title = models.CharField(max_length=200)
    blurb = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=IDEA)
    url = models.URLField(blank=True)
    published = models.BooleanField(default=True)
    order = models.IntegerField(default=0)

    class Meta:
        """Model metadata."""

        ordering = ['order', 'title']

    def __str__(self):
        """Return the string representation."""
        return self.title
