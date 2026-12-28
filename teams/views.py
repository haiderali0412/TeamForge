from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from projects.models import Project
from .forms import TeamApplicationForm
from .models import TeamApplication
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST
from .models import TeamApplication
from django.contrib import messages
from django.contrib import messages
from django.views.decorators.http import require_POST
from notifications.models import Notification



@login_required
def apply_project_view(request, project_id):

    project = get_object_or_404(Project, id=project_id)

    if project.owner == request.user:
        return redirect('project_list')
    existing_application = TeamApplication.objects.filter(
    project=project,
    applicant=request.user).exists()

    if existing_application:
       return redirect('project_list')

    if request.method == 'POST':
        form = TeamApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)
            application.project = project
            application.applicant = request.user
            application.save()

            return redirect('project_list')

    else:
        form = TeamApplicationForm()

    return render(
        request,
        'teams/apply_project.html',
        {'form': form, 'project': project}
    )

@login_required
def my_applications_view(request):

    applications = TeamApplication.objects.filter(
        project__owner=request.user
    ).select_related('project', 'applicant').order_by('-applied_at')

    return render(
        request,
        'teams/my_applications.html',
        {'applications': applications}
    )# Create your views here.
@login_required
@require_POST
def update_application_status(request, application_id):
    application = get_object_or_404(
        TeamApplication,
        id=application_id,
        project__owner=request.user
    )

    status = request.POST.get('status')

    if status == 'Accepted':

        accepted_count = TeamApplication.objects.filter(
            project=application.project,
            status='Accepted'
        ).count()

        available_slots = application.project.team_size - 1

        if accepted_count >= available_slots:
            messages.error(
                request,
                "Sorry! This project's team is already full."
            )
            return redirect('my_applications')

    if status in ['Accepted', 'Rejected']:
        application.status = status
        application.save()
        if status == 'Accepted':
            message = (f"Congratulations! Your application for "f"{application.project.title} has been accepted.")
        else:
            message = (f"Sorry! Your application for "f"{application.project.title} has been rejected.")

        Notification.objects.create(user=application.applicant,message=message)

        messages.success(
            request,
            f"Application {status.lower()} successfully!"
        )

    return redirect('my_applications')
@login_required
def team_members_view(request):

    members = TeamApplication.objects.filter(
        project__owner=request.user,
        status='Accepted'
    ).select_related('project', 'applicant')

    return render(
        request,
        'teams/team_members.html',
        {'members': members}
    )
@login_required
def apply_project_view(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if project.owner == request.user:
        messages.error(request, "You cannot apply to your own project.")
        return redirect('project_list')

    existing_application = TeamApplication.objects.filter(
        project=project,
        applicant=request.user
    ).exists()

    if existing_application:
        messages.warning(request, "You have already applied to this project!")
        return redirect('project_list')

    if request.method == 'POST':
        form = TeamApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)
            application.project = project
            application.applicant = request.user
            application.save()

            messages.success(request, "Your application was submitted successfully!")
            return redirect('project_list')

    else:
        form = TeamApplicationForm()

    return render(request, 'teams/apply_project.html', {
        'form': form,
        'project': project
    })