from django.db import models

from users.models import User


class Email(models.Model):
    subject = models.CharField(max_length=255, verbose_name="Тема письма")
    message = models.TextField(verbose_name="Письмо")
    owner = models.ForeignKey(
        to=User,
        on_delete=models.SET_NULL,
        related_name="emails",
        verbose_name="Владелец сообщения",
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.subject

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"
        permissions = [
            ("can_view_all_emails", "Просмотр всех сообщений"),
        ]


class Recipient(models.Model):
    email = models.EmailField(verbose_name="Электронная почта", unique=True, help_text="Пример: v@gmail.com")
    full_name = models.CharField(verbose_name="ФИО", max_length=100)
    comment = models.TextField(verbose_name="Комментарий", blank=True)
    owner = models.ForeignKey(
        to=User, on_delete=models.SET_NULL, verbose_name="Владелец получателя", blank=True, null=True
    )

    class Meta:
        verbose_name = "Получатель рассылки"
        verbose_name_plural = "Получатели рассылки"
        permissions = [
            ("can_view_all_recipients", "Просмотр всех получателей"),
        ]

    def __str__(self):
        return self.full_name


class Mailing(models.Model):
    status_choices = [
        ("created", "Рассылка создана"),
        ("started", "Рассылка запущена"),
        ("finished", "Рассылка завершена"),
    ]

    first_send = models.DateTimeField(verbose_name="Дата и время первой отправки")
    last_send = models.DateTimeField(verbose_name="Дата и время окончания отправки")
    status = models.CharField(max_length=20, verbose_name="Статус рассылки", choices=status_choices)
    email = models.ForeignKey(to=Email, on_delete=models.CASCADE, verbose_name="Сообщение")
    recipients = models.ManyToManyField(to=Recipient, verbose_name="Получатели")
    owner = models.ForeignKey(
        to=User, on_delete=models.SET_NULL, verbose_name="Владелец рассылки", blank=True, null=True
    )

    def __str__(self):
        return f"Рассылка {self.id}: {self.status}"

    class Meta:
        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"
        permissions = [
            ("can_view_all_mailings", "Просмотр всех рассылок"),
            ("can_disable_mailings", "Отключение рассылок"),
        ]


class MailingAttempt(models.Model):
    status_choices = [
        ("success", "Успешно"),
        ("failed", "Не успешно"),
    ]
    date_time = models.DateTimeField(verbose_name="Время попытки")
    status = models.CharField(max_length=20, verbose_name="Статус попытки", choices=status_choices)
    server_response = models.TextField(verbose_name="Ответ почтового сервиса")
    mailing = models.ForeignKey(
        to=Mailing, on_delete=models.CASCADE, verbose_name="Рассылка", related_name="mailing_attempts"
    )

    def __str__(self):
        return f"Попытка {self.mailing_id}: {self.status}"
