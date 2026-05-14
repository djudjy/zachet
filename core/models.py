from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)

    def __str__(self):
        return f"Профиль: {self.user.username}"


class Event(models.Model):
    EVENT_TYPES = [
        ("party", "Вечеринка"),
        ("hackathon", "Хакатон"),
        ("lecture", "Лекция"),
        ("exhibition", "Выставка"),
        ("festival", "Фестиваль"),
        ("esports", "Киберспортивный турнир"),
        ("meetup", "Встреча по интересам"),
    ]

    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="events")
    title = models.CharField(max_length=120)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES)
    description = models.TextField()
    place = models.CharField(max_length=120)
    date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return self.title

    def average_rating(self):
        data = self.ratings.all()
        if not data.exists():
            return None
        return round(sum(item.value for item in data) / data.count(), 1)


class Comment(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]


class Rating(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="ratings")
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    value = models.PositiveSmallIntegerField()

    class Meta:
        unique_together = ("event", "author")

