from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ProjectForm
from .models import Project
from django.db.models import Q


@login_required
def create_project_view(request):

    if request.method == 'POST':
        form = ProjectForm(request.POST)

        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()

            return redirect('project_list')

    else:
        form = ProjectForm()

    return render(request, 'projects/create_project.html', {'form': form})

def project_list_view(request):
    projects = Project.objects.all().order_by('-created_at')

    search_query = request.GET.get('search', '')
    category = request.GET.get('category', '')

    if search_query:
        projects = projects.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(required_skills__icontains=search_query) |
            Q(category__icontains=search_query)
        )

    if category:
        projects = projects.filter(category=category)

    return render(
        request,
        'projects/project_list.html',
        {
            'projects': projects,
            'search_query': search_query,
            'selected_category': category,
        }
    )

@login_required
def edit_project_view(request, project_id):
    project = Project.objects.get(id=project_id, owner=request.user)

    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)

        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form = ProjectForm(instance=project)

    return render(
        request,
        'projects/create_project.html',
        {'form': form, 'edit_mode': True}
    )


@login_required
def delete_project_view(request, project_id):
    project = Project.objects.get(id=project_id, owner=request.user)

    if request.method == 'POST':
        project.delete()
        return redirect('project_list')

    return render(
        request,
        'projects/delete_project.html',
        {'project': project}
    )
# Create your views here.
