from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError, ObjectDoesNotExist
from MyApp import forms
from MyApp.models import Person, Task, StatusOptions


def home(request):
    return render(request, "home.html")


def register(request):
    if request.method == "POST":
        form = forms.RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['tz'],
                password=form.cleaned_data['password']
            )
            person = form.save(commit=False)
            person.user = user
            person.save()
            return redirect('login')
    else:
        form = forms.RegisterForm()
    return render(request, "register.html", {'form': form})


@login_required
def tasks(request):
    try:
        current_person = request.user.person
    except ObjectDoesNotExist:
        return HttpResponseForbidden("למשתמש זה אין פרופיל עובד (Person) מקושר.")

    form = forms.TasksForm()

    if request.method == "POST":
        if current_person.isAdmin:
            form = forms.TasksForm(request.POST)
            if form.is_valid():
                try:
                    task = form.save(commit=False)
                    task.status = StatusOptions.NEW
                    task.team = current_person.team
                    task.save()
                    return redirect('tasks')
                except ValidationError as e:
                    form.add_error(None, e)
        else:
            return HttpResponseForbidden("רק מנהל רשאי להוסיף משימות")

    all_tasks = Task.objects.filter(team=current_person.team)

    context = {
        'form': form,
        'tasks': all_tasks,
        'current_status': 'ALL',
        'is_admin': current_person.isAdmin
    }
    return render(request, "Tasks.html", context)


@login_required
def claim_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    current_person = request.user.person

    if task.person is None and not current_person.isAdmin:
        task.person = current_person
        task.status = StatusOptions.IN_PROGRESS
        task.save()
    return redirect('tasks')


@login_required
def update_status(request, status_name, task_id):
    task = get_object_or_404(Task, id=task_id)
    current_person = request.user.person

    is_owner = task.person == current_person
    is_admin = current_person.isAdmin

    if is_owner or is_admin:
        task.status = status_name.upper()
        task.save()
        return redirect('tasks')
    else:
        return HttpResponseForbidden("אין לך הרשאה לעדכן את הסטטוס של משימה זו")


@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.user.person.isAdmin and task.person is None:
        task.delete()
    else:
        return HttpResponseForbidden("המשימה משויכת לעובד, לא ניתן למחוק אותה")
    return redirect('tasks')


@login_required
def update_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    current_person = request.user.person

    if not current_person.isAdmin or task.person is not None:
        return HttpResponseForbidden("המשימה משויכת לעובד, לא ניתן לערוך אותה")

    if request.method == 'POST':
        form = forms.TasksForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('tasks')
    else:
        form = forms.TasksForm(instance=task)
    return render(request, "tasks.html", {'form': form, 'task': task, 'is_admin': current_person.isAdmin})


@login_required
def getByStatus(request, status_name):
    current_person = request.user.person
    if status_name == 'ALL':
        return redirect('tasks')

    team_tasks = Task.objects.filter(status=status_name.upper(), team=current_person.team)

    context = {
        'tasks': team_tasks,
        'form': forms.TasksForm(),
        'current_status': status_name,
        'is_admin': current_person.isAdmin
    }
    return render(request, "Tasks.html", context)


@login_required
def getByWorker(request, worker_id):
    current_person = request.user.person
    team_members = Person.objects.filter(team=current_person.team)

    if worker_id == "unassigned":
        tasks_list = Task.objects.filter(person__isnull=True, team=current_person.team)
    else:
        tasks_list = Task.objects.filter(person_id=worker_id, team=current_person.team)

    context = {
        'tasks': tasks_list,
        'form': forms.TasksForm(),
        'current_status': 'ALL',
        'current_worker': worker_id,
        'team_members': team_members,
        'is_admin': current_person.isAdmin
    }
    return render(request, "Tasks.html", context)