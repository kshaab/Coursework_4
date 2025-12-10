from django.core.management.base import BaseCommand

from mailings.models import Mailing
from mailings.services import MailingAttemptService


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        mailings = Mailing.objects.all()
        if not mailings:
            self.stdout.write(self.style.WARNING("Нет доступных рассылок"))
            return
        for mailing in mailings:
            self.stdout.write(f"Отправка рассылки {mailing.id}")
            MailingAttemptService.send_email(mailing)
            self.stdout.write(self.style.SUCCESS(f"Рассылка {mailing.id} завершена"))
