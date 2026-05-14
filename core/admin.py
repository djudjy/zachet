from django.contrib import admin
from .models import Comment, Event, Profile, Rating

admin.site.register(Profile)
admin.site.register(Event)
admin.site.register(Comment)
admin.site.register(Rating)

