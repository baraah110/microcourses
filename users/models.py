# core/users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    class Roles(models.TextChoices):
        STUDENT = "student", _("Student")
        INSTRUCTOR = "instructor", _("Instructor")
        ADMIN = "admin", _("Admin")

    email = models.EmailField(_("email address"), unique=True)
    role = models.CharField(
        max_length=20,
        choices=Roles.choices,
        default=Roles.STUDENT,
    )
    bio = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)

    # اجعل البريد هو اسم المستخدم الأساسي
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def str(self):
        return f"{self.email} ({self.role})"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    phone_number = models.CharField(max_length=30, blank=True, null=True)
    country = models.CharField(max_length=60, blank=True, null=True)
    language = models.CharField(max_length=10, default="en")
    timezone = models.CharField(max_length=50, default="UTC")
    social_links = models.JSONField(default=dict, blank=True)  # {"linkedin": "...", "github": "..."}

    def str(self):
        return f"Profile: {self.user.email}"


class ActivityLog(models.Model):
    class Actions(models.TextChoices):
        LOGIN = "login", _("Login")
        LOGOUT = "logout", _("Logout")
        ENROLL = "enroll", _("Enroll")
        LESSON_VIEW = "lesson_view", _("Lesson View")
        REVIEW = "review", _("Review")
        PROFILE_UPDATE = "profile_update", _("Profile Update")
        PASSWORD_CHANGE = "password_change", _("Password Change")

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="activities")
    action = models.CharField(max_length=50, choices=Actions.choices)
    timestamp = models.DateTimeField(auto_now_add=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ("-timestamp",)

    def str(self):
        return f"{self.user.email} -> {self.action} @ {self.timestamp:%Y-%m-%d %H:%M}"