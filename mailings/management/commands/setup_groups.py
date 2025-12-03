from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        group, created = Group.objects.get_or_create(name="Менеджеры")
        can_view_all_emails = Permission.objects.get(codename="can_view_all_emails")
        can_view_all_recipients = Permission.objects.get(codename="can_view_all_recipients")
        can_view_all_mailings = Permission.objects.get(codename="can_view_all_mailings")
        can_disable_mailings = Permission.objects.get(codename="can_disable_mailings")
        can_view_all_users = Permission.objects.get(codename="can_view_all_users")
        can_block_users = Permission.objects.get(codename="can_block_users")
        group.permissions.add(
            can_view_all_emails,
            can_view_all_recipients,
            can_view_all_mailings,
            can_disable_mailings,
            can_view_all_users,
            can_block_users,
        )
        self.stdout.write(self.style.SUCCESS("The group 'Менеджеры' was successfully created"))
