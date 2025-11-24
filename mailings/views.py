from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DeleteView, ListView, DetailView, TemplateView

from mailings.forms import EmailForm, RecipientsForm, MailingForm
from mailings.models import Email, Recipient, Mailing


class HomeView(TemplateView):
    template_name = "index.html"

class EmailCreateView(CreateView):
    model = Email
    form_class = EmailForm
    template_name = "email_form.html"
    success_url = reverse_lazy("mailings:email")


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


class EmailDetailView(DetailView):
    model = Email
    template_name = "email_detail.html"
    context_object_name = "email"


class RecipientCreateView(CreateView):
    model = Recipient
    form_class = RecipientsForm
    template_name = "recipient_form.html"
    context_object_name = "recipient"
    success_url = reverse_lazy("mailings:recipients")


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


class RecipientDetailView(DetailView):
    model = Recipient
    template_name = "recipient_detail.html"
    context_object_name = "recipient"


class MailingCreateView(CreateView):
    model = Mailing
    form_class = MailingForm
    template_name = "mailing_form.html"
    context_object_name = "mailing"
    success_url = reverse_lazy("mailings:mailing_detail")


class MailingUpdateView(UpdateView):
    model = Mailing
    form_class = MailingForm
    template_name = "mailing_form.html"
    success_url = reverse_lazy("mailings:mailing_detail")

    def get_success_url(self):
        return reverse("mailings:mailing_detail", args=[self.kwargs.get("pk")])


class MailingDeleteView(DeleteView):
    model = Mailing
    template_name = "mailing_confirm_delete.html"
    success_url = reverse_lazy("mailings:mailing")


class MailingListView(ListView):
    model = Mailing
    template_name = "mailing_list.html"
    context_object_name = "mailings"


class MailingDetailView(DetailView):
    model = Mailing
    template_name = "mailing_detail.html"
    context_object_name = "mailing_detail"
