from django.contrib import admin

from mailings.models import Email, Recipient, Mailing


@admin.register(Email)
class EmailAdmin(admin.ModelAdmin):
    list_display = ("id", "subject")


@admin.register(Recipient)
class RecipientAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "full_name", "comment")
    list_filter = ("email",)
    search_fields = (
        "email",
        "full_name",
    )


@admin.register(Mailing)
class MailingAdmin(admin.ModelAdmin):
    list_display = ("first_send", "last_send", "status")
    list_filter = ("status",)

