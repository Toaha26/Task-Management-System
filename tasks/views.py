from django.shortcuts import get_object_or_404, redirect, redirect, render
from django.template.context_processors import request
from django.utils.html import escape, strip_tags
from .models import Task
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required



# Create your views here.
@login_required
def home(request):

    if request.method == 'POST':
        title = request.POST.get('title').strip()

        if title:
            Task.objects.create(title=title, user = request.user)
            messages.success(request, 'Task added Successfully')
        return redirect('home_url')

    tasks = Task.objects.filter(user = request.user)

    context = {
        'tasks' : tasks
    }

    return render(request, 'home.html', context)


@login_required
def edit_task(request, id):
        task = get_object_or_404(Task, id=id, user = request.user)

        if request.method == 'POST':
            task.title = request.POST.get('title').strip()
            task.description = request.POST.get('description')
            task.status = request.POST.get('status')
            task.save()

            return redirect('home_url')
        return render(request, 'edit.html', {'task':task})

def delete_task(request, id):
        task = get_object_or_404(Task, id=id, user = request.user)
        task.delete()

        return redirect('home_url')


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not username or not password or not confirm_password:
            return render(request, 'register.html', {
                'error': 'You should fill up all the fields'
            })

        if password != confirm_password:
            return render(request, 'register.html', {
                'error': 'Passwords do not match'
            })

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {
                'error': 'This username is already taken'
            })

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect('home_url')

    return render(request, 'register.html')


def user_login(request):

    if request .method == 'POST':
     username = request.POST.get('username')
     password = request.POST.get('password')

     user = authenticate(request, username=username, password=password)

     if user is not None:
        login(request, user)
        return redirect('home_url')
     else:
          return render(request, 'login.html', {
                      'error': 'username or password is wrong'
                  })

    return render(request, 'login.html')


def user_logout(request):
    logout(request,)
    return redirect('login_url')

