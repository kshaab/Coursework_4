from django.shortcuts import render
from django.views.generic import DeleteView, DetailView, ListView, UpdateView
from django.views.generic.edit import CreateView
from clients.models import Recipient


class RecipientCreateView(CreateView):
    model = Recipient
    fields = ['full_name', 'email', 'comment']

class RecipientUpdateView(UpdateView):
    model = Recipient
    fields = ['full_name', 'email', 'comment']

class RecipientDeleteView(DeleteView):
    model = Recipient

class RecipientDetailView(DetailView):
    model = Recipient

class RecipientListView(ListView):
    model = Recipient

