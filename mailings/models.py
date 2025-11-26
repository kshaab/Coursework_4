from django.db import models


class Email(models.Model):
    subject = models.CharField(max_length=255, verbose_name="Тема письма")
    message = models.TextField(verbose_name="Письмо")

    def __str__(self):
        return self.subject

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"


class Recipient(models.Model):
    email = models.EmailField(verbose_name="Электронная почта", unique=True, help_text="Пример: v@gmail.com")
    full_name = models.CharField(verbose_name="ФИО", max_length=100)
    comment = models.TextField(verbose_name="Комментарий", blank=True)

    class Meta:
        verbose_name = "Получатель рассылки"
        verbose_name_plural = "Получатели рассылки"

    def __str__(self):
        return self.full_name


class Mailing(models.Model):
    status_choices = [
        ("created", "Рассылка создана"),
        ("started", "Рассылка запущенна"),
        ("finished", "Рассылка завершена"),
    ]

    first_send = models.DateTimeField(verbose_name="Дата и время первой отправки")
    last_send = models.DateTimeField(verbose_name="Дата и время окончания отправки")
    status = models.CharField(max_length=20, verbose_name="Статус рассылки", choices=status_choices)
    email = models.ForeignKey(to=Email, on_delete=models.CASCADE, verbose_name="Сообщение")
    recipients = models.ManyToManyField(to=Recipient, verbose_name="Получатели")

    def __str__(self):
        return f"Рассылка {self.id}: {self.status}"

    class Meta:
        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"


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
