


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.http import JsonResponse
from django.utils import timezone
from django.db import models  # Add this import
from .models import SharedItem
from .forms import ShareItemForm

User = get_user_model()

@login_required
def desktop(request):
    shared_items = SharedItem.objects.filter(
        models.Q(shared_with=request.user) | 
        models.Q(is_public=True)
    ).distinct()
    
    total_shared = SharedItem.objects.filter(shared_by=request.user).count()
    
    return render(request, 'sharing/desktop.html', {
        'shared_items': shared_items,
        'total_shared': total_shared,
    })



@login_required
def desktop(request):
    shared_items = SharedItem.objects.filter(
        models.Q(shared_with=request.user) | 
        models.Q(is_public=True)
    ).distinct()
    
    total_shared = SharedItem.objects.filter(shared_by=request.user).count()
    
    return render(request, 'sharing/desktop.html', {
        'shared_items': shared_items,
        'total_shared': total_shared,
    })

@login_required
def share_item(request):
    if request.method == 'POST':
        form = ShareItemForm(request.POST, request.FILES)
        if form.is_valid():
            shared_item = form.save(commit=False)
            shared_item.shared_by = request.user
            
            usernames = request.POST.get('usernames', '').strip()
            if usernames:
                username_list = [username.strip() for username in usernames.split(',')]
                users = User.objects.filter(username__in=username_list)
                shared_item.save()
                shared_item.shared_with.set(users)
            else:
                shared_item.is_public = True
                shared_item.save()
            
            return redirect('desktop')
    else:
        form = ShareItemForm()
    
    return render(request, 'sharing/share.html', {'form': form})

@login_required
def delete_item(request, item_id):
    item = get_object_or_404(SharedItem, id=item_id, shared_by=request.user)
    if request.method == 'POST':
        item.delete()
    return redirect('desktop')

@login_required
def get_users(request):
    query = request.GET.get('q', '')
    users = User.objects.filter(username__icontains=query).exclude(id=request.user.id)[:10]
    user_list = [{'username': user.username} for user in users]
    return JsonResponse(user_list, safe=False)