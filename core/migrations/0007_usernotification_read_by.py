from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0006_studioquestion_article_key_points_and_more"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(
            model_name="usernotification",
            name="read_by",
            field=models.ManyToManyField(
                blank=True,
                related_name="read_zely_notifications",
                to=settings.AUTH_USER_MODEL,
            ),
        ),
    ]
