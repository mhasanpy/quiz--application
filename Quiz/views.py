from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import AddQuestionForm, CreateUserForm
from .models import ExamResult, QuesModel


@login_required(login_url='login')
def home(request):
    if request.method == 'POST':
        questions = QuesModel.objects.all()[:25]
        correct = sum(q.ans == request.POST.get(f'question_{q.id}') for q in questions)
        total = len(questions)
        score = correct * 1
        total_score = total * 1
        ExamResult.objects.create(user=request.user, score=score, total_score=total_score, correct_answers=correct, wrong_answers=total - correct, time_taken=int(request.POST.get('timer', 0) or 0))
        return render(request, 'result.html', {
            'score': score, 'time': request.POST.get('timer', 0), 'correct': correct,
            'wrong': total - correct, 'percent': (correct / total * 100) if total else 0,
            'total': total, 'total_score': total_score,
        })

    questions = list(QuesModel.objects.all()[:25])
    for question in questions:
        question.options = [('option1', question.op1), ('option2', question.op2), ('option3', question.op3), ('option4', question.op4)]
    return render(request, 'home.html', {'questions': questions})


def addQuestion(request):
    if not request.user.is_staff:
        messages.error(request, 'Only an administrator can add questions.')
        return redirect('home')
    form = AddQuestionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Question added successfully.')
        return redirect('home')
    return render(request, 'addQuestion.html', {'form': form})


@login_required(login_url='login')
def examResults(request):
    if not request.user.is_staff:
        messages.error(request, 'Only an administrator can view exam results.')
        return redirect('home')
    return render(request, 'exam_results.html', {'results': ExamResult.objects.select_related('user')})


def registerPage(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = CreateUserForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Account created successfully. Please log in.')
        return redirect('login')
    return render(request, 'register.html', {'form': form})


def loginPage(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        user = authenticate(request, username=request.POST.get('username', '').strip(), password=request.POST.get('password', ''))
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        messages.error(request, 'Username or password is incorrect.')
    return render(request, 'login.html')


def logoutPage(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')
