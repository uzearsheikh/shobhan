from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CreatorProfile, CreatorTask
from apps.orders.models import Review

@login_required
def creator_dashboard(request):
    if not request.user.is_creator() and not request.user.is_admin_user():
        return redirect('customer_dashboard')
    
    try:
        profile = request.user.creator_profile
    except:
        profile = CreatorProfile.objects.create(user=request.user)
    
    tasks = CreatorTask.objects.filter(creator=request.user).order_by('-created_at')
    pending_tasks = tasks.filter(status__in=['assigned', 'in_progress'])
    completed_tasks = tasks.filter(status='completed')
    
    return render(request, 'creator/dashboard.html', {
        'profile': profile,
        'tasks': tasks,
        'pending_tasks': pending_tasks,
        'completed_tasks': completed_tasks,
    })

@login_required
def upload_product(request):
    if not request.user.is_creator():
        return redirect('customer_dashboard')
    from apps.products.models import Product, Category
    if request.method == 'POST':
        name = request.POST.get('name')
        desc = request.POST.get('description')
        story = request.POST.get('story', '')
        price = request.POST.get('price_inr')
        credits = request.POST.get('price_credits', 0)
        image = request.FILES.get('image')
        Product.objects.create(
            name=name, description=desc, story=story,
            price_inr=price, price_credits=credits,
            image=image, creator=request.user,
        )
        messages.success(request, 'Product uploaded for review!')
        return redirect('creator_dashboard')
    return render(request, 'creator/upload_product.html')

@login_required
def submit_task(request, task_id):
    task = get_object_or_404(CreatorTask, id=task_id, creator=request.user)
    if request.method == 'POST':
        image = request.FILES.get('result_image')
        if image:
            task.result_image = image
        task.status = 'submitted'
        task.save()
        messages.success(request, 'Task submitted!')
    return redirect('creator_dashboard')

@login_required
def become_creator(request):
    if request.method == 'POST':
        bio = request.POST.get('bio', '')
        specialization = request.POST.get('specialization', '')
        portfolio = request.POST.get('portfolio_link', '')
        request.user.role = 'creator'
        request.user.save()
        CreatorProfile.objects.get_or_create(
            user=request.user,
            defaults={'bio': bio, 'specialization': specialization, 'portfolio_link': portfolio}
        )
        messages.success(request, 'You are now a creator! Await admin approval.')
        return redirect('creator_dashboard')
    return render(request, 'creator/become_creator.html')
