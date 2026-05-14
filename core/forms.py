from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Event, Comment, Profile, Rating


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username", "password1", "password2")


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("avatar",)


class EventForm(forms.ModelForm):
    date = forms.DateTimeField(
        label="Дата и время",
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
        input_formats=["%Y-%m-%dT%H:%M"],
    )

    class Meta:
        model = Event
        fields = ("title", "event_type", "description", "place", "date")


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ("text",)
        widgets = {
            "text": forms.Textarea(attrs={"rows": 3, "placeholder": "Напишите комментарий"}),
        }


class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ("value",)
        widgets = {
            "value": forms.Select(choices=[(i, str(i)) for i in range(1, 6)]),
        }
