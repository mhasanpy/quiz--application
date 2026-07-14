from django.core.management.base import BaseCommand
from Quiz.models import QuesModel

Q = [
('Who developed Python?', 'Guido van Rossum', 'James Gosling', 'Dennis Ritchie', 'Bjarne Stroustrup', 'option1'),
('Which keyword defines a function in Python?', 'func', 'define', 'def', 'function', 'option3'),
('Which type stores key-value pairs?', 'List', 'Tuple', 'Set', 'Dictionary', 'option4'),
('Which brackets create a Python list?', '{}', '[]', '()', '<>', 'option2'),
('Which block handles Python exceptions?', 'if / else', 'try / except', 'for / while', 'match / case', 'option2'),
('What is Django?', 'A Python web framework', 'A database', 'A language', 'A CSS framework', 'option1'),
('Which command creates a Django project?', 'django-admin startproject', 'manage.py runserver', 'manage.py startapp', 'manage.py migrate', 'option1'),
('Which command creates a Django app?', 'startproject', 'python manage.py startapp', 'makemigrations', 'createapp', 'option2'),
('Where are Django models defined?', 'views.py', 'urls.py', 'models.py', 'settings.py', 'option3'),
('Which command creates migration files?', 'migrate', 'makemigrations', 'runserver', 'shell', 'option2'),
('Which command applies migrations?', 'migrate', 'startapp', 'collectstatic', 'test', 'option1'),
('Which file maps URLs to views?', 'admin.py', 'forms.py', 'urls.py', 'apps.py', 'option3'),
('How do you show a template variable?', '{{ variable }}', '[[ variable ]]', '<% variable %>', '$(variable)', 'option1'),
('What does Django ORM do?', 'Writes CSS', 'Queries databases with Python', 'Creates images', 'Compiles code', 'option2'),
('Which tag protects a POST form?', '{% static %}', '{% csrf_token %}', '{% url %}', '{% load %}', 'option2'),
('Which command starts the development server?', 'start', 'serve', 'python manage.py runserver', 'server', 'option3'),
('Where are Django project settings stored?', 'settings.py', 'models.py', 'urls.py', 'wsgi.py', 'option1'),
('Which method submits form data?', 'GET', 'POST', 'PUT', 'DELETE', 'option2'),
('What does login_required do?', 'Deletes a user', 'Requires login before opening a page', 'Creates admin', 'Encrypts data', 'option2'),
('Which model field stores short text?', 'CharField', 'ImageField', 'ForeignKey', 'FileField', 'option1'),
('What does a Django view return?', 'A table', 'An HTTP response', 'Only CSS', 'A model', 'option2'),
('Which command opens the Django shell?', 'python manage.py shell', 'manage.py console', 'django terminal', 'manage.py open', 'option1'),
('Which folder holds Django HTML templates?', 'static', 'templates', 'migrations', 'media', 'option2'),
('What is the default Django admin URL?', '/dashboard/', '/admin/', '/staff/', '/manage/', 'option2'),
('Which keyword stops a loop?', 'continue', 'pass', 'break', 'return', 'option3'),
]

class Command(BaseCommand):
    help = 'Replaces quiz data with 25 English exam questions.'
    def handle(self, *args, **options):
        QuesModel.objects.all().delete()
        QuesModel.objects.bulk_create([QuesModel(question=q, op1=a, op2=b, op3=c, op4=d, ans=x) for q, a, b, c, d, x in Q])
        self.stdout.write(self.style.SUCCESS('Created 25 English exam questions.'))
