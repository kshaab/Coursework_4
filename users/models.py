from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True, verbose_name="Email")
    phone_number = models.CharField(max_length=20, verbose_name="Телефон", blank=True, null=True)
    country = models.CharField(max_length=35, verbose_name="Страна", blank=True, null=True)
    avatar = models.ImageField(upload_to="avatars/", null=True, blank=True)
    token = models.CharField(max_length=100, unique=True, verbose_name="Token", blank=True, null=True)
    reset_token = models.CharField(max_length=100, unique=True, verbose_name="Reset Token", blank=True, null=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        permissions = [
            ("can_view_all_users", "Просмотр списка всех пользователей"),
            ("can_block_users", "Блокировка пользователей"),
        ]

    def __str__(self):
        return self.email
