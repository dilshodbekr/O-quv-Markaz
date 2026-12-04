from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Group

class GroupListView(ListView):
    model = Group
    template_name = 'groups/group_list.html'
    context_object_name = 'groups'

class GroupDetailView(DetailView):
    model = Group
    template_name = 'groups/group_detail.html'
    context_object_name = 'group'

class GroupCreateView(LoginRequiredMixin, CreateView):
    model = Group
    fields = ['name', 'course', 'teacher', 'start_date', 'is_active']
    template_name = 'groups/group_form.html'
    success_url = reverse_lazy('group_list')

class GroupUpdateView(LoginRequiredMixin, UpdateView):
    model = Group
    fields = ['name', 'course', 'teacher', 'start_date', 'is_active']
    template_name = 'groups/group_form.html'
    success_url = reverse_lazy('group_list')

class GroupDeleteView(LoginRequiredMixin, DeleteView):
    model = Group
    template_name = 'groups/group_confirm_delete.html'
    success_url = reverse_lazy('group_list')