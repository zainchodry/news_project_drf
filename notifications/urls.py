from django.urls import path
from .views import *

urlpatterns = [

    path(
        "my-notifications/",
        UserNotificationsView.as_view()
    ),

    path(
        "read/<int:notification_id>/",
        MarkNotificationReadView.as_view()
    ),

    path(
        "read-all/",
        MarkAllNotificationsReadView.as_view()
    ),

]