from django.contrib import admin
from .models import Goal, Profile, Exercise, Plan, UserPlan, Rating

admin.site.register(Goal)
admin.site.register(Profile)
admin.site.register(Exercise)
admin.site.register(Plan)
admin.site.register(UserPlan)
admin.site.register(Rating)