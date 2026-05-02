from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Item

class ItemListView(ListView):
    model = Item
    template_name = 'items/item_list.html'
    context_object_name = 'items'
    ordering = ['-created_at']

class ItemDetailView(DetailView):
    model = Item
    template_name = 'items/item_detail.html'
    context_object_name = 'item'

class ItemCreateView(CreateView):
    model = Item
    template_name = 'items/item_form.html'
    fields = ['name', 'description']

class ItemUpdateView(UpdateView):
    model = Item
    template_name = 'items/item_form.html'
    fields = ['name', 'description']

class ItemDeleteView(DeleteView):
    model = Item
    template_name = 'items/item_confirm_delete.html'
    success_url = reverse_lazy('item_list')
