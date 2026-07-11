# help_text-only change on Project.status (no DB schema change; keeps state consistent).
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0003_hub_models'),
    ]

    operations = [
        migrations.AlterField(
            model_name='project',
            name='status',
            field=models.CharField(
                default='Active',
                help_text='Honest status chip — e.g. "built & running", "building", "idea".',
                max_length=100),
        ),
    ]
