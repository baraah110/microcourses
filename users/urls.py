# core/users/urls.py
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    RegisterView,
    MeView,
    ProfileView,
    ChangePasswordView,
    MyActivitiesView,
)

urlpatterns = [
    # ----------------- Auth -----------------
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("auth/login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # ----------------- Account -----------------
    path("ccoaunt/me/", MeView.as_view(), name="me"),
    path("account/change-password/", ChangePasswordView.as_view(), name="change_password"),

    # ----------------- Profile -----------------
    path("profile/", ProfileView.as_view(), name="profile"),

    # ----------------- Activities -----------------
    path("activities/", MyActivitiesView.as_view(), name="my_activities"),
]
