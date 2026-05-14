from django.urls import path

from .views import (
    UserLoginView,
    UserLogoutView,
    add_comment,
    create_event,
    event_detail,
    event_list,
    profile_view,
    rate_event,
    signup_view,
)

urlpatterns = [
    path("", event_list, name="event_list"),
    path("events/<int:pk>/", event_detail, name="event_detail"),
    path("events/create/", create_event, name="create_event"),
    path("events/<int:pk>/comment/", add_comment, name="add_comment"),
    path("events/<int:pk>/rate/", rate_event, name="rate_event"),
    path("signup/", signup_view, name="signup"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    path("profile/", profile_view, name="profile"),
]

