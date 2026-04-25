from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Category, OldClothDonation
from apps.accounts.models import User

@login_required
def product_list(request):
    products = Product.objects.filter(is_available=True)
    categories = Category.objects.all()
    cat_id = request.GET.get('category')
    if cat_id:
        products = products.filter(category_id=cat_id)
    return render(request, 'customer/shop.html', {'products': products, 'categories': categories})

@login_required
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'customer/product_detail.html', {'product': product})

@login_required
def sell_clothes(request):
    if request.method == 'POST':
        desc = request.POST.get('description')
        condition = request.POST.get('condition')
        image = request.FILES.get('image')
        OldClothDonation.objects.create(
            user=request.user,
            description=desc,
            condition=condition,
            image=image,
        )
        messages.success(request, 'Clothes submitted! Admin will review and assign credits.')
        return redirect('customer_dashboard')
    return render(request, 'customer/sell_clothes.html')

@login_required
def purchase_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        pay_method = request.POST.get('pay_method')
        if pay_method == 'credits':
            if request.user.credits >= product.price_credits:
                request.user.credits -= product.price_credits
                request.user.save()
                from apps.orders.models import Order
                Order.objects.create(
                    user=request.user,
                    product=product,
                    pay_method='credits',
                    amount=0,
                    status='confirmed',
                )
                messages.success(request, f'Order placed using {product.price_credits} credits!')
                return redirect('my_orders')
            else:
                messages.error(request, 'Insufficient credits.')
        elif pay_method == 'inr':
            # Razorpay integration placeholder
            from apps.orders.models import Order
            order = Order.objects.create(
                user=request.user,
                product=product,
                pay_method='inr',
                amount=product.price_inr,
                status='pending',
            )
            return render(request, 'customer/payment.html', {
                'product': product,
                'order': order,
                'razorpay_key': 'rzp_test_YourKeyHere',
            })
    return render(request, 'customer/purchase.html', {'product': product})
