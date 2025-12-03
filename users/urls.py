from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from users.apps import UsersConfig
from users.views import (BlockUserView, PasswordResetConfirmView, PasswordResetRequestView, UserCreateView,
                         UserDetailView, UserListView, UserUpdateView, email_verification)

app_name = UsersConfig.name

urlpatterns = [
    path("login/", LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("register/", UserCreateView.as_view(), name="registration"),
    path("profile/edit/", UserUpdateView.as_view(), name="profile_edit"),
    path("profile/", UserDetailView.as_view(), name="profile"),
    path("users/<int:pk>/block/", BlockUserView.as_view(), name="block_user"),
    path("users/", UserListView.as_view(), name="users_list"),
    path("email-confirm/<str:token>/", email_verification, name="email-confirm"),
    path("reset-password/", PasswordResetRequestView.as_view(), name="password_reset"),
    path("reset-password/<str:token>/", PasswordResetConfirmView.as_view(), name="password_reset_confirm"),
]
