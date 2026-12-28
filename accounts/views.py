from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

from .forms import StudentProfileForm, CustomUserCreationForm
from .models import StudentProfile
from django.core.mail import send_mail
from projects.models import Project
from teams.models import TeamApplication
from notifications.models import Notification
@login_required
def profile_view(request):

    profile = StudentProfile.objects.filter(user=request.user).first()

    if request.method == 'POST':
        form = StudentProfileForm(request.POST, instance=profile)

        if form.is_valid():
            student_profile = form.save(commit=False)
            student_profile.user = request.user
            student_profile.save()

            return redirect('dashboard')

    else:
        form = StudentProfileForm(instance=profile)

    return render(request, 'accounts/profile.html', {'form': form})


def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = CustomUserCreationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def login_view(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})
@login_required
def dashboard_view(request):

    # Total projects created by the logged-in student
    total_projects = Project.objects.filter(
        owner=request.user
    ).count()

    # Total applications received for the student's projects
    total_applications = TeamApplication.objects.filter(
        project__owner=request.user
    ).count()

    # Total accepted team members
    accepted_members = TeamApplication.objects.filter(
        project__owner=request.user,
        status='Accepted'
    ).count()

    # Total unread notifications
    unread_notifications = Notification.objects.filter(
        user=request.user,
        is_read=False
    ).count()

    context = {
        'total_projects': total_projects,
        'total_applications': total_applications,
        'accepted_members': accepted_members,
        'unread_notifications': unread_notifications,
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )

def logout_view(request):
    logout(request)
    return redirect('login')

