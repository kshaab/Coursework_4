from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from users.apps import UsersConfig
from users.views import UserCreateView, UserUpdateView, UserDetailView

app_name = UsersConfig.name

urlpatterns = [
    path("login/", LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("register/", UserCreateView.as_view(), name="registration"),
    path("profile/edit/", UserUpdateView.as_view(), name="profile_edit"),
    path("profile/", UserDetailView.as_view(), name="profile"),
]
