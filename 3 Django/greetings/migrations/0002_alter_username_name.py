from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('greetings', '0001_initial')]
    operations = [
        migrations.AlterField(
            model_name='username',
            name='name',
            field=models.CharField(max_length=100),
        ),
    ]
