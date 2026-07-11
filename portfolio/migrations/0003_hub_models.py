# The public-hub build: enrich Project, evolve Link (public bool -> visibility),
# add Episode (Now Filming) and Offering. Applied normally (real DDL).
#
# Note on Link: every existing row is public=True, so defaulting visibility='public'
# before dropping the public column preserves them exactly -- no data migration needed.
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0002_link'),
    ]

    operations = [
        # --- Project: richer, public-safe card fields ---
        migrations.AddField(
            model_name='project',
            name='icon',
            field=models.CharField(blank=True, help_text='An emoji for the card, e.g. 🛰️', max_length=8),
        ),
        migrations.AddField(
            model_name='project',
            name='hook',
            field=models.CharField(blank=True, help_text='One-line viewer-facing hook. What it is, plainly, no homelab jargon.', max_length=240),
        ),
        migrations.AddField(
            model_name='project',
            name='salvage_note',
            field=models.CharField(blank=True, help_text='The price/salvage tag — e.g. "$30 USB radio", "$0, from the curb".', max_length=120),
        ),
        migrations.AddField(
            model_name='project',
            name='published',
            field=models.BooleanField(default=True, help_text='Show on the public site. Uncheck to hide without deleting.'),
        ),
        migrations.AlterField(
            model_name='project',
            name='description',
            field=models.TextField(blank=True),
        ),
        # --- Link: add description + visibility, then drop the old public bool ---
        migrations.AddField(
            model_name='link',
            name='description',
            field=models.CharField(blank=True, help_text='Short note for the services index.', max_length=200),
        ),
        migrations.AddField(
            model_name='link',
            name='visibility',
            field=models.CharField(
                choices=[('public', 'Public / external — shown to everyone'),
                         ('internal', 'Internal — only shown to logged-in users (.int host, LAN-only)')],
                default='public',
                help_text='public = external, always shown. internal = logged-in only; '
                          'use a .int.robotunderlord.com hostname (LAN-only) — never a raw IP.',
                max_length=10),
        ),
        migrations.RemoveField(
            model_name='link',
            name='public',
        ),
        # --- New models ---
        migrations.CreateModel(
            name='Episode',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200)),
                ('logline', models.TextField(blank=True)),
                ('tease', models.CharField(blank=True, help_text='One line on what comes next.', max_length=240)),
                ('status', models.CharField(choices=[('filming', 'Now filming'), ('latest', 'Latest — shipped'), ('planned', 'Planned')], default='filming', max_length=20)),
                ('is_current', models.BooleanField(default=False, help_text='The one episode shown in the Now Filming slot.')),
                ('order', models.IntegerField(default=0)),
            ],
            options={'ordering': ['order', 'title']},
        ),
        migrations.CreateModel(
            name='Offering',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200)),
                ('blurb', models.TextField(blank=True)),
                ('status', models.CharField(choices=[('idea', 'idea'), ('building', 'building'), ('available', 'available')], default='idea', max_length=20)),
                ('url', models.URLField(blank=True)),
                ('published', models.BooleanField(default=True)),
                ('order', models.IntegerField(default=0)),
            ],
            options={'ordering': ['order', 'title']},
        ),
    ]
