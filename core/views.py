from django.contrib.auth.forms import UserCreationForm
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Item

class ItemListView(ListView):
    model = Item
    template_name = 'core/item_list.html'
    context_object_name = 'items'
    paginate_by = 10

class ItemDetailView(DetailView):
    model = Item
    template_name = 'core/item_detail.html'
    context_object_name = 'item'

class ItemCreateView(CreateView):
    model = Item
    fields = ['title','description']
    template_name = 'core/item_form.html'

class ItemUpdateView(UpdateView):
    model = Item
    fields = ['title','description']
    template_name = 'core/item_form.html'

class ItemDeleteView(DeleteView):
    model = Item
    template_name = 'core/item_confirm_delete.html'
    success_url = reverse_lazy('core:item_list')


from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # authenticate and login
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
            return redirect('core:item_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})
