from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.forms import ModelForm

from .models import QuesModel


class CreateUserForm(UserCreationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Username', 'autocomplete': 'username'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password', 'autocomplete': 'new-password'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Confirm password', 'autocomplete': 'new-password'}))

    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')


class AddQuestionForm(ModelForm):
    class Meta:
        model = QuesModel
        fields = '__all__'
        widgets = {
            'question': forms.TextInput(attrs={'placeholder': 'Write the question'}),
            'op1': forms.TextInput(attrs={'placeholder': 'Option 1'}),
            'op2': forms.TextInput(attrs={'placeholder': 'Option 2'}),
            'op3': forms.TextInput(attrs={'placeholder': 'Option 3'}),
            'op4': forms.TextInput(attrs={'placeholder': 'Option 4'}),
            'ans': forms.Select(choices=[('option1', 'Option 1'), ('option2', 'Option 2'), ('option3', 'Option 3'), ('option4', 'Option 4')]),
        }
