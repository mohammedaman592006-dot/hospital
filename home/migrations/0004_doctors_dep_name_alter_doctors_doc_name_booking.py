from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('home', '0003_remove_doctors_dep_name_alter_doctors_doc_name'),
    ]

    operations = [
        migrations.AlterField(
            model_name='doctors',
            name='doc_name',
            field=models.CharField(max_length=225),
        ),

        migrations.CreateModel(
            name='Booking',
            fields=[
                ('id', models.BigAutoField(
                    auto_created=True,
                    primary_key=True,
                    serialize=False,
                    verbose_name='ID'
                )),
                ('p_name', models.CharField(max_length=225)),
                ('p_phone', models.CharField(max_length=10)),
                ('p_email', models.EmailField(max_length=254)),
                ('booking_date', models.DateField()),
                ('booking_on', models.DateField(auto_now_add=True)),
                ('doc_name', models.ForeignKey(
                    on_delete=models.deletion.CASCADE,
                    to='home.doctors'
                )),
            ],
        ),
    ]