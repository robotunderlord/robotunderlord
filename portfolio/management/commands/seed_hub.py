"""Seed robotunderlord.com with Eric's branded, public-safe content.

Idempotent: it owns the Project / Link / Episode / Offering tables and rewrites
them to the canonical set below, so re-running lands the same state every time.
Users, profiles and admin accounts are never touched.

    python manage.py seed_hub

Content is public-safe (viewer-facing framing, no homelab jargon, no PII, no
internal topology). Internal links use .int.robotunderlord.com hostnames, which
only resolve on-LAN via ns1 — so even a logged-in user off-network sees the link
but cannot reach it. Never put a raw LAN IP here.
"""
from django.core.management.base import BaseCommand
from django.db import transaction

from portfolio.models import Episode, Link, Offering, Project

PROJECTS = [
    dict(order=1, icon='🛰️', title='Weather Off a Dish', codename='VardaWeather',
         hook='A backyard dish and a $30 USB radio pull live weather-satellite images straight out of the sky.',
         description='Full-disk pictures of the whole Earth — storms, infrared, the lot — come raining '
                     'down every few minutes, no internet required, and turn into a local weather page.',
         salvage_note='$30 USB radio + a dish', status='built & running'),
    dict(order=2, icon='🧙📞', title='The Wizard That Phones You', codename='Gandalf',
         hook='An AI that rings the house and talks back in a cloned wizard voice — all local, no cloud.',
         description='He calls the kitchen phone and greets you as Gandalf, in a voice he was never '
                     'recorded saying. Voice-cloning, raw telephony and a homelab brain in one whimsical package.',
         salvage_note='a USB mic + a scavenged battlestation', status='built & running'),
    dict(order=3, icon='🎙️', title='WireTap', codename='',
         hook='A live wiretap on the wizard\'s phone calls — listen in and replay them, the public-radio show made real.',
         description='Sub-second live listen plus a recordings archive for the phone line, warm-analog '
                     'themed and OBS-ready. Pairs with the phoning-wizard as its own little broadcast.',
         salvage_note='software, on salvaged hosts', status='building'),
    dict(order=4, icon='🚨', title='Red Alert', codename='',
         hook='Say the word and the whole place goes to Star Trek red alert: lights pulse red, a klaxon sounds.',
         description='The house cosplays the Enterprise — a homelab dressed as a starship bridge, panels '
                     'styled like TNG\'s LCARS. Instantly legible, instantly fun.',
         salvage_note='smart bulbs + a salvaged siren', status='built & running'),
    dict(order=5, icon='⚡', title='The House That Watches Its Own Power', codename='',
         hook='Clamp sensors turn the breaker panel into a live, dollar-costed map of every watt. It once caught a running toilet.',
         description='Reconciled to the real power bill, three years of history, a per-appliance view of '
                     'where the money goes — and it noticed a leak the plumber would have missed.',
         salvage_note='clamp sensors on the panel', status='built & running'),
    dict(order=6, icon='🌱', title='The Greenhouse That Runs Itself', codename='Samwise',
         hook='A salvaged industrial controller waters the garden by temperature and humidity — and keeps going even if the network dies.',
         description='Serious industrial control (four valve zones, climate-triggered misting) dressed up '
                     'as a Star Trek console. Saves the tomatoes with or without the wifi.',
         salvage_note='a secondhand industrial controller', status='built & running'),
    dict(order=7, icon='🗄️', title='The Salvaged Rack', codename='Middle Earth',
         hook='A genuinely serious homelab built on a shoestring from used enterprise gear, every host named for a Tolkien place.',
         description='The nervous system behind all of it — retired datacenter drives and boards given a '
                     'second life. Enterprise-grade work at curb-and-Goodwill prices. That\'s the whole point.',
         salvage_note='used enterprise gear, cheap', status='built & running'),
    dict(order=8, icon='🔭', title='The Kiddie-Pool Radio Telescope', codename='',
         hook='The moonshot: a DIY dish — a concrete kiddie pool for a reflector — aimed at catching a picture from a satellite.',
         description='Barely started, gloriously ambitious. A build-in-public series waiting to happen: '
                     'the most saveitforparts idea in the whole pile.',
         salvage_note='a concrete kiddie pool', status='idea / early'),
]

# Public links — external, shown to everyone.
PUBLIC_LINKS = [
    dict(order=1, label='GitHub', url='https://github.com/erdmann79',
         description='Where the code lives.'),
    dict(order=2, label='LinkedIn', url='https://www.linkedin.com/in/programmingericerdmann',
         description='The day-job side.'),
]

# Internal links — the LAN services index. Shown ONLY to logged-in users and never
# rendered into anonymous HTML. .int hostnames resolve on-LAN only (ns1), so the
# boundary holds even for a logged-in user off-network. Never a raw IP here.
INTERNAL_LINKS = [
    dict(order=1, label='WireTap', url='https://call.robotunderlord.com/',
         description='Live call-audio tap + recordings for the wizard\'s phone line.'),
    dict(order=2, label='Home Assistant', url='https://hass.int.robotunderlord.com/',
         description='The house brain — dashboards, automations, red alert.'),
    dict(order=3, label='Task board', url='https://board.int.robotunderlord.com/',
         description='Vikunja — everything is a ticket.'),
    dict(order=4, label='Monitoring', url='https://grafana.int.robotunderlord.com/',
         description='Grafana / LibreNMS — the lab\'s vitals.'),
]

EPISODES = [
    dict(order=1, title='Weather Off a Dish', status=Episode.FILMING, is_current=True,
         logline='A dish and a thirty-dollar radio in the backyard, and full-disk pictures of the Earth '
                 'come raining down every few minutes — storms, infrared, the whole planet, no internet '
                 'required. I\'m filming how it works, cheap part by cheap part. …It came in nice.',
         tease='After this: the AI wizard that phones me in his own voice.'),
]

OFFERINGS = [
    dict(order=1, title='Watch / Subscribe', status=Offering.BUILDING,
         blurb='The channel itself — the videos, free, showing every seam. The real offering, coming soon.'),
    dict(order=2, title='Build-alongs & parts lists', status=Offering.IDEA,
         blurb='The salvage BOM for an episode — here\'s exactly what I bought and what it cost — so you can build it too.'),
    dict(order=3, title='Support the bench', status=Offering.IDEA,
         blurb='A tip jar, if and when it exists — keeps the salvage flowing. No paywalls on the teaching. That was never the deal.'),
    dict(order=4, title='Ask / commission', status=Offering.IDEA,
         blurb='Got a dead thing you want brought back to life? Say hi.'),
]


class Command(BaseCommand):
    """Management command that seeds the canonical branded content."""

    help = 'Seed robotunderlord.com with the canonical branded content (idempotent).'

    @transaction.atomic
    def handle(self, *args, **options):
        """Rewrite the content tables to the canonical set defined above."""
        Project.objects.all().delete()
        Link.objects.all().delete()
        Episode.objects.all().delete()
        Offering.objects.all().delete()

        for p in PROJECTS:
            Project.objects.create(**p)
        for link in PUBLIC_LINKS:
            Link.objects.create(visibility=Link.PUBLIC, **link)
        for link in INTERNAL_LINKS:
            Link.objects.create(visibility=Link.INTERNAL, **link)
        for e in EPISODES:
            Episode.objects.create(**e)
        for o in OFFERINGS:
            Offering.objects.create(**o)

        self.stdout.write(self.style.SUCCESS(
            f'Seeded: {Project.objects.count()} projects, '
            f'{Link.objects.filter(visibility=Link.PUBLIC).count()} public + '
            f'{Link.objects.filter(visibility=Link.INTERNAL).count()} internal links, '
            f'{Episode.objects.count()} episode(s), {Offering.objects.count()} offering(s).'))
