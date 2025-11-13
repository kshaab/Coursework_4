from django.shortcuts import render
from django.views.generic import CreateView, UpdateView, DeleteView, ListView

from mailings.models import Email


class EmailCreateView(CreateView):
    model = Email

class EmailUpdateView(UpdateView):
    model = Email

class EmailDeleteView(DeleteView):
    model = Email

class EmailListView(ListView):
    model = Email

