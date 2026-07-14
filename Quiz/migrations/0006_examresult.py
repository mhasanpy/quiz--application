from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies = [('Quiz', '0005_auto_20210512_1453'), migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [migrations.CreateModel(name='ExamResult', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('score', models.PositiveIntegerField()), ('total_score', models.PositiveIntegerField()),
        ('correct_answers', models.PositiveIntegerField()), ('wrong_answers', models.PositiveIntegerField()),
        ('time_taken', models.PositiveIntegerField(default=0)), ('submitted_at', models.DateTimeField(auto_now_add=True)),
        ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='exam_results', to=settings.AUTH_USER_MODEL)),
    ], options={'ordering': ['-submitted_at']})]
