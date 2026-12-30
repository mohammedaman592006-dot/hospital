
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('home', '0002_doctors'),
    ]

    operations = [
        migrations.AlterField(
            model_name='doctors',
            name='dep_name',
            field=models.ForeignKey(
                to='home.department',
                on_delete=django.db.models.deletion.CASCADE,
                null=True,
                blank=True
            ),
        ),
    ]
