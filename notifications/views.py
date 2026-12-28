from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Notification

@login_required
def notification_list_view(request):
    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    # Mark all displayed notifications as read
    notifications.filter(is_read=False).update(is_read=True)

    return render(
        request,
        'notifications/notification_list.html',
        {'notifications': notifications}
    )