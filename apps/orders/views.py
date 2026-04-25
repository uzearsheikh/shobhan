from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order, Review
from apps.products.models import Product, OldClothDonation
from apps.accounts.models import User

@login_required
def customer_dashboard(request):
    if request.user.is_admin_user():
        return redirect('admin_dashboard')
    if request.user.is_creator():
        return redirect('creator_dashboard')
    
    recent_orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]
    donations = OldClothDonation.objects.filter(user=request.user).order_by('-created_at')[:3]
    featured_products = Product.objects.filter(is_available=True)[:6]
    
    return render(request, 'customer/dashboard.html', {
        'recent_orders': recent_orders,
        'donations': donations,
        'featured_products': featured_products,
        'user': request.user,
    })

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'customer/my_orders.html', {'orders': orders})

@login_required
def add_review(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    if request.method == 'POST':
        rating = request.POST.get('rating', 5)
        comment = request.POST.get('comment', '')
        Review.objects.get_or_create(
            order=order,
            defaults={'user': request.user, 'rating': rating, 'comment': comment}
        )
        messages.success(request, 'Review submitted!')
    return redirect('my_orders')

@login_required
def payment_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order.status = 'confirmed'
    order.save()
    messages.success(request, 'Payment successful! Order confirmed.')
    return redirect('my_orders')

@login_required
def ai_design_studio(request):
    return render(request, 'customer/ai_studio.html')
