from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.accounts.models import User
from apps.orders.models import Order, Review
from apps.products.models import Product, OldClothDonation
from apps.creators.models import CreatorProfile, CreatorTask

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_admin_user():
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper

@admin_required
def admin_dashboard(request):
    total_users = User.objects.count()
    total_orders = Order.objects.count()
    total_revenue = sum(o.amount for o in Order.objects.filter(status='completed', pay_method='inr'))
    pending_donations = OldClothDonation.objects.filter(status='pending').count()
    pending_creators = CreatorProfile.objects.filter(is_approved=False).count()
    recent_orders = Order.objects.order_by('-created_at')[:10]
    
    return render(request, 'admin_panel/dashboard.html', {
        'total_users': total_users,
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'pending_donations': pending_donations,
        'pending_creators': pending_creators,
        'recent_orders': recent_orders,
    })

@admin_required
def manage_orders(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'admin_panel/orders.html', {'orders': orders})

@admin_required
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if request.method == 'POST':
        order.status = request.POST.get('status')
        order.save()
        messages.success(request, 'Order status updated.')
    return redirect('manage_orders')

@admin_required
def manage_donations(request):
    donations = OldClothDonation.objects.all().order_by('-created_at')
    return render(request, 'admin_panel/donations.html', {'donations': donations})

@admin_required
def review_donation(request, donation_id):
    donation = get_object_or_404(OldClothDonation, id=donation_id)
    if request.method == 'POST':
        action = request.POST.get('action')
        credits = int(request.POST.get('credits', 0))
        note = request.POST.get('note', '')
        if action == 'approve':
            donation.status = 'approved'
            donation.credits_assigned = credits
            donation.admin_note = note
            donation.user.credits += credits
            donation.user.save()
            messages.success(request, f'Approved! {credits} credits assigned to {donation.user.username}.')
        else:
            donation.status = 'rejected'
            donation.admin_note = note
            messages.info(request, 'Donation rejected.')
        donation.save()
    return redirect('manage_donations')

@admin_required
def manage_creators(request):
    creators = CreatorProfile.objects.all().select_related('user')
    return render(request, 'admin_panel/creators.html', {'creators': creators})

@admin_required
def approve_creator(request, creator_id):
    profile = get_object_or_404(CreatorProfile, id=creator_id)
    profile.is_approved = True
    profile.save()
    messages.success(request, f'{profile.user.username} approved as creator!')
    return redirect('manage_creators')

@admin_required
def assign_task(request, creator_id):
    profile = get_object_or_404(CreatorProfile, id=creator_id)
    if request.method == 'POST':
        title = request.POST.get('title')
        desc = request.POST.get('description')
        deadline = request.POST.get('deadline')
        payment = request.POST.get('payment', 0)
        image = request.FILES.get('cloth_image')
        CreatorTask.objects.create(
            creator=profile.user,
            title=title, description=desc,
            deadline=deadline, payment_amount=payment,
            cloth_image=image,
        )
        messages.success(request, 'Task assigned!')
    return redirect('manage_creators')

@admin_required
def manage_products(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'admin_panel/products.html', {'products': products})

@admin_required
def add_product(request):
    from apps.products.models import Category
    if request.method == 'POST':
        name = request.POST.get('name')
        desc = request.POST.get('description')
        story = request.POST.get('story', '')
        price = request.POST.get('price_inr')
        credits = request.POST.get('price_credits', 0)
        image = request.FILES.get('image')
        Product.objects.create(
            name=name, description=desc, story=story,
            price_inr=price, price_credits=credits, image=image,
        )
        messages.success(request, 'Product added!')
        return redirect('manage_products')
    categories = Category.objects.all()
    return render(request, 'admin_panel/add_product.html', {'categories': categories})

@admin_required
def toggle_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.is_available = not product.is_available
    product.save()
    return redirect('manage_products')
