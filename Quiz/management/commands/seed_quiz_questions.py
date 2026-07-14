from django.core.management.base import BaseCommand

from Quiz.models import QuesModel


QUESTIONS = [
    ("Python এ list তৈরির জন্য কোন বন্ধনী ব্যবহার করা হয়?", "()", "[]", "{}", "<>", "option2"),
    ("Python এ function তৈরির keyword কোনটি?", "func", "function", "def", "define", "option3"),
    ("Python এ dictionary key-value আকারে data রাখে।", "True", "False", "Only string", "Only number", "option1"),
    ("Django কী ধরনের framework?", "JavaScript framework", "Python web framework", "Database", "Operating system", "option2"),
    ("নতুন Django project তৈরির command কোনটি?", "django new", "django-admin startproject", "python newproject", "django create", "option2"),
    ("Django application তৈরির command কোনটি?", "python manage.py startapp", "django-admin newapp", "python app.py", "django createapp", "option1"),
    ("Django তে URL route সাধারণত কোন ফাইলে লেখা হয়?", "models.py", "views.py", "urls.py", "forms.py", "option3"),
    ("Django তে database model কোথায় define করা হয়?", "models.py", "settings.py", "urls.py", "admin.py", "option1"),
    ("Django template-এ dynamic value দেখাতে কোন syntax ব্যবহার হয়?", "[[ value ]]", "{{ value }}", "<% value %>", "$(value)", "option2"),
    ("Migration file তৈরি করার command কোনটি?", "python manage.py migrate", "python manage.py makemigrations", "python manage.py runserver", "python manage.py collectstatic", "option2"),
    ("Migration database-এ apply করার command কোনটি?", "python manage.py migrate", "python manage.py makemigrations", "python manage.py shell", "python manage.py test", "option1"),
    ("Django development server চালুর command কোনটি?", "python manage.py serve", "python manage.py start", "python manage.py runserver", "django-admin run", "option3"),
    ("Django ORM কী কাজে ব্যবহার হয়?", "CSS লেখার জন্য", "Database query করার জন্য", "Image editing-এর জন্য", "Server বন্ধ করার জন্য", "option2"),
    ("Django admin panel-এর default URL কোনটি?", "/dashboard/", "/admin/", "/panel/", "/manage/", "option2"),
    ("Python-এ class define করতে কোন keyword ব্যবহার হয়?", "object", "class", "new", "struct", "option2"),
    ("Python-এ loop বন্ধ করতে কোন statement ব্যবহার হয়?", "stop", "end", "break", "exit", "option3"),
    ("Django তে POST form নিরাপদ রাখতে কোন template tag জরুরি?", "{% csrf_token %}", "{% static %}", "{% load admin %}", "{% url %}", "option1"),
    ("Django settings সাধারণত কোন ফাইলে থাকে?", "settings.py", "config.py", "project.py", "server.py", "option1"),
    ("Python-এ exception handle করতে কোন block ব্যবহার হয়?", "if / else", "try / except", "for / while", "class / object", "option2"),
    ("Django তে HTML template সাধারণত কোন folder-এ রাখা হয়?", "static", "templates", "migrations", "media", "option2"),
]


class Command(BaseCommand):
    help = "Adds Python and Django questions until the quiz contains 25 questions."

    def handle(self, *args, **options):
        needed = max(0, 25 - QuesModel.objects.count())
        added = 0
        for question in QUESTIONS:
            if not needed:
                break
            if QuesModel.objects.filter(question=question[0]).exists():
                continue
            QuesModel.objects.create(
                question=question[0], op1=question[1], op2=question[2],
                op3=question[3], op4=question[4], ans=question[5],
            )
            added += 1
            needed -= 1
        self.stdout.write(self.style.SUCCESS(
            f"Added {added} questions. Total: {QuesModel.objects.count()}"
        ))
