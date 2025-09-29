from django.db import models
from accounts.models import User

class Goal(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    

    def __str__(self):
        return self.name

class Profile(models.Model):
    ACTIVITY_CHOICES = [
        ("light", "Light"),
        ("medium", "Medium"),
        ("active", "Active"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    height = models.FloatField(blank=True, null=True)
    weight = models.FloatField(blank=True, null=True)
    activity_level = models.CharField(max_length=10, choices=ACTIVITY_CHOICES, blank=True, null=True)
    goal = models.ForeignKey(Goal, on_delete=models.SET_NULL, null=True, blank=True)
    age = models.PositiveIntegerField(blank=True, null=True)

    def __str__(self):
        return f"Profile of {self.user.full_name}"

class Exercise(models.Model):
    DIFFICULTY_CHOICES = [
        ("easy", "Easy"),
        ("medium", "Medium"),
        ("hard", "Hard"),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    muscle_group = models.CharField(max_length=50)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES)
    media_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

class Plan(models.Model):
    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
        ("Both", "Both"),
    ]

    title = models.CharField(max_length=150)
    description = models.TextField()
    exercises = models.ManyToManyField(Exercise, related_name="plans", blank=True)
    nutrition_notes = models.TextField(blank=True, null=True)
    target_goal = models.ForeignKey(Goal, on_delete=models.CASCADE, related_name="plans")
    gender_specific = models.CharField(max_length=10, choices=GENDER_CHOICES, default="Both")
    min_age = models.PositiveIntegerField(default=12)
    max_age = models.PositiveIntegerField(default=100)
    activity_level = models.CharField(max_length=10, choices=Profile.ACTIVITY_CHOICES, blank=True, null=True)

    def __str__(self):
        return self.title

class UserPlan(models.Model):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("completed", "Completed"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_plans")
    plan = models.ForeignKey(Plan, on_delete=models.CASCADE, related_name="user_plans")
    start_date = models.DateField(auto_now_add=True)
    end_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")
    progress = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.user.full_name} - {self.plan.title}"

class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="ratings")
    plan = models.ForeignKey(Plan, on_delete=models.CASCADE, related_name="ratings")
    stars = models.PositiveIntegerField(default=1)
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "plan")

    def __str__(self):
        return f"{self.plan.title} - {self.stars} stars by {self.user.full_name}"
    









