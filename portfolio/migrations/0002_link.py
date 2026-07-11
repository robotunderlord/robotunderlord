# Baseline for the pre-existing portfolio_link table.
#
# The Link table was created on the live DB without a recorded migration (Django's
# state had no Link, yet the physical table exists with columns:
#   id, label, url, public(bool), order
# This migration reproduces that exact schema so migration state matches reality.
# It is applied with `migrate portfolio 0002 --fake` (the table already exists);
# real schema evolution happens in 0003.
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Link',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('label', models.CharField(max_length=100)),
                ('url', models.URLField()),
                ('public', models.BooleanField(default=True, help_text='Visible to anonymous visitors. If false, only shown to logged-in users.')),
                ('order', models.IntegerField(default=0)),
            ],
            options={
                'ordering': ['order', 'label'],
            },
        ),
    ]
