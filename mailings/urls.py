from django.urls import path
from django.views.decorators.cache import cache_page

from mailings.apps import MailingsConfig
from mailings.views import (DisableMailingView, EmailCreateView, EmailDeleteView, EmailDetailView, EmailListView,
                            EmailUpdateView, MailingCreateView, MailingDeleteView, MailingDetailView, MailingListView,
                            MailingReportView, MailingsRunView, MailingUpdateView, RecipientCreateView,
                            RecipientDeleteView, RecipientDetailView, RecipientListView, RecipientUpdateView)

app_name = MailingsConfig.name

urlpatterns = [
    path("email/", cache_page(60)(EmailListView.as_view()), name="email"),
    path("email/<int:pk>/", EmailDetailView.as_view(), name="email_detail"),
    path("email/new/", EmailCreateView.as_view(), name="email_new"),
    path("email/<int:pk>/update/", EmailUpdateView.as_view(), name="email_update"),
    path("email/<int:pk>/delete/", EmailDeleteView.as_view(), name="email_delete"),
    path("recipient/", cache_page(60)(RecipientListView.as_view()), name="recipients"),
    path("recipient/new/", RecipientCreateView.as_view(), name="recipient_new"),
    path("recipient/<int:pk>/update/", RecipientUpdateView.as_view(), name="recipient_update"),
    path("recipient/<int:pk>/delete/", RecipientDeleteView.as_view(), name="recipient_delete"),
    path("recipient/<int:pk>/", RecipientDetailView.as_view(), name="recipient_detail"),
    path("mailing/", cache_page(60)(MailingListView.as_view()), name="mailing"),
    path("mailing/new/", MailingCreateView.as_view(), name="mailing_new"),
    path("mailing/<int:pk>/update/", MailingUpdateView.as_view(), name="mailing_update"),
    path("mailing/<int:pk>/delete/", MailingDeleteView.as_view(), name="mailing_delete"),
    path("mailing/<int:pk>/", MailingDetailView.as_view(), name="mailing_detail"),
    path("mailing/<int:pk>/send/", MailingsRunView.as_view(), name="mailing_send"),
    path("mailing/reports/", MailingReportView.as_view(), name="mailings_report"),
    path("mailing/<int:pk>/disable/", DisableMailingView.as_view(), name="disable_mailing"),
]
