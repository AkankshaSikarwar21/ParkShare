from django.db import migrations, models
from django.core.validators import MinValueValidator, MaxValueValidator

class Migration(migrations.Migration):
    dependencies = [("parking", "0001_initial")]
    operations = [
        migrations.AddField(model_name="parkingspace", name="latitude", field=models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True, validators=[MinValueValidator(-90), MaxValueValidator(90)])),
        migrations.AddField(model_name="parkingspace", name="longitude", field=models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True, validators=[MinValueValidator(-180), MaxValueValidator(180)])),
    ]
