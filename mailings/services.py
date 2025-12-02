from django.utils import timezone

from django.core.mail import send_mail

from crswrk_4 import settings
from mailings.models import MailingAttempt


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
