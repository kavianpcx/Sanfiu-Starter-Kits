import django.core.validators
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='SiteProfile',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(blank=True, max_length=80)),
                ('hero_title', models.CharField(blank=True, max_length=120)),
                ('hero_description', models.CharField(blank=True, max_length=300)),
                ('contact_email', models.EmailField(blank=True, max_length=254)),
                ('logo', models.ImageField(blank=True, upload_to='branding/')),
                ('cover', models.ImageField(blank=True, upload_to='branding/')),
                ('video', models.FileField(blank=True, upload_to='videos/', validators=[django.core.validators.FileExtensionValidator(['mp4', 'webm'])])),
                ('video_description', models.TextField(blank=True, help_text='Text alternative or transcript for the video.')),
            ],
            options={
                'verbose_name': 'website settings',
                'verbose_name_plural': 'website settings',
            },
        ),
        migrations.CreateModel(
            name='SavedPlace',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('slug', models.SlugField(max_length=200)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'constraints': [models.UniqueConstraint(fields=('user', 'slug'), name='unique_saved_place')],
            },
        ),
    ]
