from django.utils import timezone

from django.contrib.auth.mixins import PermissionRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views import View
from django.views.generic import CreateView, UpdateView, DeleteView, ListView, DetailView, TemplateView

from mailings.forms import EmailForm, RecipientsForm, MailingForm
from mailings.models import Email, Recipient, Mailing, MailingAttempt
from mailings.services import MailingAttemptService


class HomeView(TemplateView):
    template_name = "index.html"

    def get_context_data(self, **kwargs):
            context = super().get_context_data(**kwargs)
            now = timezone.now()
            context["mailings_count"] = Mailing.objects.count()
            context["active_mailings_count"] = Mailing.objects.filter(
                status="started",
                first_send__lte=now,
                last_send__gte=now,
            ).count()
            context["unique_recipients_count"] = Recipient.objects.values("email").distinct().count()
            return context

class EmailCreateView(CreateView):
    model = Email
    form_class = EmailForm
    template_name = "email_form.html"
    success_url = reverse_lazy("mailings:email")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class EmailUpdateView(UpdateView):
    model = Email
    form_class = EmailForm
    template_name = "email_form.html"
    success_url = reverse_lazy("mailings:email")

    def get_success_url(self):
        return reverse("mailings:email_detail", args=[self.kwargs.get("pk")])


class EmailDeleteView(DeleteView):
    model = Email
    template_name = "email_confirm_delete.html"
    success_url = reverse_lazy("mailings:email")


class EmailListView(ListView):
    model = Email
    template_name = "email_list.html"
    context_object_name = "emails"
    paginate_by = 3
    ordering = ["id"]

    def get_queryset(self):
        user = self.request.user
        if user.has_perm("mailings.can_view_all_emails"):
            return Email.objects.all()
        return Email.objects.filter(owner=user)


class EmailDetailView(DetailView):
    model = Email
    template_name = "email_detail.html"
    context_object_name = "email"

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.has_perm("mailings.can_view_all_emails"):
            return qs
        return qs.filter(owner=self.request.user)


class RecipientCreateView(CreateView):
    model = Recipient
    form_class = RecipientsForm
    template_name = "recipient_form.html"
    context_object_name = "recipient"
    success_url = reverse_lazy("mailings:recipients")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class RecipientUpdateView(UpdateView):
    model = Recipient
    form_class = RecipientsForm
    template_name = "recipient_form.html"
    success_url = reverse_lazy("mailings:recipients")

    def get_success_url(self):
        return reverse("mailings:recipient_detail", args=[self.kwargs.get("pk")])


class RecipientDeleteView(DeleteView):
    model = Recipient
    template_name = "recipient_confirm_delete.html"
    success_url = reverse_lazy("mailings:recipients")


class RecipientListView(ListView):
    model = Recipient
    template_name = "recipients_list.html"
    context_object_name = "recipients"
    paginate_by = 4
    ordering = ["id"]

    def get_queryset(self):
        user = self.request.user
        if user.has_perm("mailings.can_view_all_recipients"):
            return Recipient.objects.all()
        return Recipient.objects.filter(owner=user)


class RecipientDetailView(DetailView):
    model = Recipient
    template_name = "recipient_detail.html"
    context_object_name = "recipient"


class MailingCreateView(CreateView):
    model = Mailing
    form_class = MailingForm
    template_name = "mailing_form.html"
    context_object_name = "mailing"
    success_url = reverse_lazy("mailings:mailing")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["users"] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class MailingUpdateView(UpdateView):
    model = Mailing
    form_class = MailingForm
    template_name = "mailing_form.html"
    success_url = reverse_lazy("mailings:mailing_detail")

    def get_success_url(self):
        return reverse("mailings:mailing_detail", args=[self.kwargs.get("pk")])

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["users"] = self.request.user
        return kwargs


class MailingDeleteView(DeleteView):
    model = Mailing
    template_name = "mailing_confirm_delete.html"
    success_url = reverse_lazy("mailings:mailing")


class MailingListView(ListView):
    model = Mailing
    template_name = "mailing_list.html"
    context_object_name = "mailings"

    def get_queryset(self):
        user = self.request.user
        if user.has_perm("mailings.can_view_all_mailings"):
            return Mailing.objects.all().order_by("-id")
        return Mailing.objects.filter(owner=user).order_by("-id")


class MailingDetailView(DetailView):
    model = Mailing
    template_name = "mailing_detail.html"
    context_object_name = "mailing"


class MailingsRunView(View):
    def get(self, request, pk):
        mailing = get_object_or_404(Mailing, pk=pk)
        MailingAttemptService.send_email(mailing)
        return redirect("mailings:mailing_detail", pk=pk)


class MailingReportView(ListView):
    model = MailingAttempt
    template_name = "mailing_report.html"
    context_object_name = "attempts"

    def get_queryset(self):
        user = self.request.user
        if user.has_perm("mailings.can_view_all_mailings"):
            return MailingAttempt.objects.select_related("mailing").order_by("-date_time")
        return MailingAttempt.objects.filter(
            mailing__owner=user
        ).order_by("-date_time")


class DisableMailingView(PermissionRequiredMixin, View):
    permission_required = "mailings.can_disable_mailings"

    def get(self, request, pk):
        mailing = get_object_or_404(Mailing, pk=pk)
        mailing.is_active = False
        mailing.save()
        return redirect("mailings:mailing_detail", pk=pk)
