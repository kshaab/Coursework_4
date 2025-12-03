from django.core.cache import cache
from django.core.mail import send_mail
from django.utils import timezone

from crswrk_4 import settings
from crswrk_4.settings import CACHE_ENABLED
from mailings.models import Email, Mailing, MailingAttempt, Recipient


class MailingAttemptService:

    @staticmethod
    def send_email(mailing):
        recipients = mailing.recipients.all()

        for recipient in recipients:
            try:
                result = send_mail(
                    subject=mailing.email.subject,
                    message=mailing.email.message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[recipient.email],
                    fail_silently=False,
                )
                if result == 1:
                    status = "success"
                    response = "Успешно"
                else:
                    status = "failed"
                    response = "Не успешно"

            except Exception as e:
                status = "failed"
                response = str(e)

            MailingAttempt.objects.create(
                mailing=mailing,
                status=status,
                server_response=response,
                date_time=timezone.now(),
            )


class MailingsService:

    @staticmethod
    def get_emails_from_cache():
        """Список сообщений с низкоуровневым кешированием"""
        if not CACHE_ENABLED:
            return Email.objects.all()
        key = "email"
        email = cache.get(key)
        if email is not None:
            return email
        email = list(Email.objects.all())
        cache.set(key, email)
        return email

    @staticmethod
    def get_recipients_from_cache():
        """Список получателей с низкоуровневым кешированием"""
        if not CACHE_ENABLED:
            return Recipient.objects.all()
        key = "recipient"
        recipient = cache.get(key)
        if recipient is not None:
            return recipient
        recipient = list(Recipient.objects.all())
        cache.set(key, recipient)
        return recipient

    @staticmethod
    def get_mailing_from_cache():
        """Список рассылок с низкоуровневым кешированием"""
        if not CACHE_ENABLED:
            return Mailing.objects.all()
        key = "mailing"
        mailing = cache.get(key)
        if mailing is not None:
            return mailing
        mailing = list(Mailing.objects.all())
        cache.set(key, mailing)
        return mailing
