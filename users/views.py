import secrets

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.views import LogoutView
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy, reverse
from django.views import View
from django.views.generic import CreateView, UpdateView, DetailView, ListView

from crswrk_4.settings import EMAIL_HOST_USER
from users.forms import UserRegisterForm, UserUpdateForm, PasswordResetRequestForm, SetNewPasswordForm
from users.models import User


class UserCreateView(CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = "registration.html"
    success_url = reverse_lazy("users:login")

    def form_valid(self, form):
        user = form.save()
        user.is_active = False
        token = secrets.token_hex(16)
        user.token = token
        user.save()
        host = self.request.get_host()
        url = f"http://{host}/users/email-confirm/{token}"
        send_mail(
            subject="Подтверждение почты",
            message= f"Привет! Для подтверждения почты перейди по ссылке {url}",
            from_email=EMAIL_HOST_USER,
            recipient_list=[user.email],
        )
        return super().form_valid(form)

def email_verification(request, token):
    user = get_object_or_404(User, token=token)
    user.is_active = True
    user.save()
    return redirect(reverse("users:login"))



class UserUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = "profile_edit.html"
    success_url = reverse_lazy("users:profile")

    def get_object(self, queryset=None):
        return self.request.user


class UserDetailView(LoginRequiredMixin, DetailView):
    model = User
    template_name = "profile.html"
    context_object_name = "user_profile"

    def get_object(self, queryset=None):
        return self.request.user


class UserListView(LoginRequiredMixin, ListView):
    model = User
    template_name = "users_list.html"
    context_object_name = "users"
    permission_required = "users.can_view_all_users"

class BlockUserView(PermissionRequiredMixin, View):
    permission_required = "mailings.can_block_users"
    def get(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        user.is_active = False
        user.save()
        return redirect("users:users_list")


class PasswordResetRequestView(View):
    def get(self, request):
        form = PasswordResetRequestForm()
        return render(request, "password_reset_request.html", {"form": form})
    def post(self, request):
        form = PasswordResetRequestForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            user = User.objects.filter(email=email).first()
            if user:
                token = secrets.token_hex(16)
                user.reset_token = token
                user.save()
                host = request.get_host()
                url = f"http://{host}/users/reset-password/{token}/"
                send_mail(
                    subject="Сброс пароля",
                    message=f"Перейдите по ссылке для сброса пароля: {url}",
                    from_email=EMAIL_HOST_USER,
                    recipient_list=[user.email],
                )
            return redirect("users:password_reset_done")
        return render(request, "password_reset_request.html", {"form": form})

class PasswordResetConfirmView(View):
    def get(self, request, token):
        user = User.objects.filter(reset_token=token).first()
        if not user:
            return redirect("users:login")
        form = SetNewPasswordForm(user)
        return render(request, "password_reset_confirm.html", {"form": form})

    def post(self, request, token):
        user = User.objects.filter(reset_token=token).first()
        if not user:
            return redirect("users:login")
        form = SetNewPasswordForm(user, request.POST)
        if form.is_valid():
            form.save()
            user.reset_token = None
            user.save()
            return redirect("users:login")
        return render(request, "password_reset_confirm.html", {"form": form})