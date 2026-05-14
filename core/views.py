from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CommentForm, EventForm, ProfileForm, RatingForm, SignUpForm
from .models import Event, Rating


def event_list(request):
    events = Event.objects.select_related("author").all()
    return render(request, "core/event_list.html", {"events": events})


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    comment_form = CommentForm()
    rating_form = RatingForm()

    user_rating = None
    if request.user.is_authenticated:
        user_rating = Rating.objects.filter(event=event, author=request.user).first()

    return render(
        request,
        "core/event_detail.html",
        {
            "event": event,
            "comment_form": comment_form,
            "rating_form": rating_form,
            "user_rating": user_rating,
        },
    )


@login_required
def create_event(request):
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.author = request.user
            event.save()
            return redirect("event_detail", pk=event.pk)
    else:
        form = EventForm()
    return render(request, "core/create_event.html", {"form": form})


@login_required
def add_comment(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.event = event
            comment.author = request.user
            comment.save()
    return redirect("event_detail", pk=pk)


@login_required
def rate_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == "POST":
        form = RatingForm(request.POST)
        if form.is_valid():
            Rating.objects.update_or_create(
                event=event,
                author=request.user,
                defaults={"value": form.cleaned_data["value"]},
            )
    return redirect("event_detail", pk=pk)


def signup_view(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("event_list")
    else:
        form = SignUpForm()
    return render(request, "core/signup.html", {"form": form})


class UserLoginView(LoginView):
    template_name = "core/login.html"
    authentication_form = AuthenticationForm


class UserLogoutView(LogoutView):
    pass


@login_required
def profile_view(request):
    profile = request.user.profile
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile)
    return render(request, "core/profile.html", {"form": form})
