from django.urls import path
from . import views

urlpatterns = [
    path(
        'apply/<int:project_id>/',
        views.apply_project_view,
        name='apply_project'
    ),
    path(
        'my-applications/',
        views.my_applications_view,
        name='my_applications'
    ),
    path(
        'update-application/<int:application_id>/',
        views.update_application_status,
        name='update_application_status'
    ),
    path(
        'team-members/',
        views.team_members_view,
        name='team_members'
    ),
]