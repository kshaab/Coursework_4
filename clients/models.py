from django.db import models


class Recipient(models.Model):
    email = models.EmailField(verbose_name="Электронная почта", unique=True, help_text="Пример: v@gmail.com")
    full_name = models.CharField(verbose_name= "ФИО", max_length=100)
    comment = models.TextField(verbose_name="Комментарий", blank=True)

    class Meta:
        verbose_name = "Получатель рассылки"
        verbose_name_plural = "Получатели рассылки"

    def __str__(self):
        return self.full_name


