from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, ItemForm
from .models import Item
from django.db.models import Q

# Home
def home(request):
    return render(request, 'home.html')


# Signup
def signup(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegisterForm()

    return render(request, 'signup.html', {'form': form})


# Dashboard
@login_required
def dashboard(request):
    items = Item.objects.all().order_by('-created_at')
    return render(request, 'dashboard.html', {'items': items})


# Add Lost Item
@login_required
def add_lost(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.user = request.user
            item.item_type = 'lost'
            item.save()
            return redirect('dashboard')
    else:
        form = ItemForm()

    return render(request, 'add_item.html', {'form': form, 'type': 'Lost'})


# Add Found Item
@login_required
def add_found(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.user = request.user
            item.item_type = 'found'
            item.save()
            return redirect('dashboard')
    else:
        form = ItemForm()

    return render(request, 'add_item.html', {'form': form, 'type': 'Found'})

@login_required
def lost_items(request):
    items = Item.objects.filter(item_type='lost').order_by('-created_at')
    return render(request, 'lost_items.html', {'items': items})


@login_required
def found_items(request):
    items = Item.objects.filter(item_type='found').order_by('-created_at')
    return render(request, 'found_items.html', {'items': items})

from django.shortcuts import get_object_or_404

@login_required
def edit_item(request, id):
    item = get_object_or_404(Item, id=id, user=request.user)

    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ItemForm(instance=item)

    return render(request, 'add_item.html', {'form': form})

@login_required
def delete_item(request, id):
    item = get_object_or_404(Item, id=id, user=request.user)
    item.delete()
    return redirect('dashboard')

@login_required
def mark_claimed(request, id):
    item = get_object_or_404(Item, id=id, user=request.user)
    item.claimed = True
    item.save()
    return redirect('dashboard')

@login_required
def found_items(request):
    query = request.GET.get('q')

    items = Item.objects.filter(item_type='found')

    if query:
        items = items.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(location__icontains=query)
        )

    return render(request, 'found_items.html', {'items': items})