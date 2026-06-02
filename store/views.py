from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Product, Category, Cart, CartItem, Order, OrderItem, Review, Wishlist, Coupon
from django.utils import timezone

def home(request):
    products = Product.objects.filter(available=True)[:8]
    categories = Category.objects.all()
    top_rated = Product.objects.filter(available=True, reviews__isnull=False).distinct()[:4]
    return render(request, 'store/home.html', {'products': products, 'categories': categories, 'top_rated': top_rated})

def product_list(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()
    category_slug = request.GET.get('category')
    query = request.GET.get('q', '')
    selected_category = None

    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=selected_category)

    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(category__name__icontains=query))

    return render(request, 'store/product_list.html', {
        'products': products, 'categories': categories,
        'selected_category': selected_category, 'query': query
    })

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    related = Product.objects.filter(category=product.category, available=True).exclude(id=product.id)[:4]
    reviews = product.reviews.all()
    user_review = None
    if request.user.is_authenticated:
        user_review = reviews.filter(user=request.user).first()
    gallery = product.images.all()
    return render(request, 'store/product_detail.html', {
        'product': product, 'related': related,
        'reviews': reviews, 'user_review': user_review, 'gallery': gallery
    })

@login_required
def add_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '').strip()
        if rating and comment:
            Review.objects.update_or_create(
                product=product, user=request.user,
                defaults={'rating': rating, 'comment': comment}
            )
            messages.success(request, 'Review submitted!')
    return redirect('product_detail', slug=product.slug)

@login_required
def wishlist(request):
    wishlist_obj, _ = Wishlist.objects.get_or_create(user=request.user)
    return render(request, 'store/wishlist.html', {'wishlist': wishlist_obj})

@login_required
def toggle_wishlist(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    wishlist_obj, _ = Wishlist.objects.get_or_create(user=request.user)
    if product in wishlist_obj.products.all():
        wishlist_obj.products.remove(product)
        messages.info(request, f'"{product.name}" removed from wishlist.')
    else:
        wishlist_obj.products.add(product)
        messages.success(request, f'"{product.name}" added to wishlist!')
    return redirect(request.META.get('HTTP_REFERER', 'wishlist'))

@login_required
def cart(request):
    cart_obj, _ = Cart.objects.get_or_create(user=request.user)
    return render(request, 'store/cart.html', {'cart': cart_obj})

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_obj, _ = Cart.objects.get_or_create(user=request.user)
    item, created = CartItem.objects.get_or_create(cart=cart_obj, product=product)
    if not created:
        item.quantity += 1
        item.save()
    messages.success(request, f'"{product.name}" added to cart.')
    return redirect('cart')

@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('cart')

@login_required
def checkout(request):
    cart_obj, _ = Cart.objects.get_or_create(user=request.user)
    if not cart_obj.items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart')

    coupon = None
    discount = 0
    coupon_code = request.session.get('coupon_code', '')
    if coupon_code:
        try:
            coupon = Coupon.objects.get(code=coupon_code, active=True, valid_from__lte=timezone.now(), valid_to__gte=timezone.now())
            discount = (cart_obj.get_total() * coupon.discount_percent) / 100
        except Coupon.DoesNotExist:
            pass

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'apply_coupon':
            code = request.POST.get('coupon_code', '').strip()
            try:
                c = Coupon.objects.get(code=code, active=True, valid_from__lte=timezone.now(), valid_to__gte=timezone.now())
                request.session['coupon_code'] = code
                messages.success(request, f'Coupon "{code}" applied! {c.discount_percent}% off.')
            except Coupon.DoesNotExist:
                messages.error(request, 'Invalid or expired coupon.')
            return redirect('checkout')

        address = request.POST.get('address')
        if not address:
            messages.error(request, 'Please provide a shipping address.')
            return render(request, 'store/checkout.html', {'cart': cart_obj, 'discount': discount, 'coupon': coupon})

        total = cart_obj.get_total()
        order = Order.objects.create(
            user=request.user, total_price=total,
            discount_amount=discount, shipping_address=address, coupon=coupon
        )
        for item in cart_obj.items.all():
            OrderItem.objects.create(order=order, product=item.product, quantity=item.quantity, price=item.product.price)
        cart_obj.items.all().delete()
        if 'coupon_code' in request.session:
            del request.session['coupon_code']
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('order_list')

    return render(request, 'store/checkout.html', {'cart': cart_obj, 'discount': discount, 'coupon': coupon, 'coupon_code': coupon_code})

@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/order_list.html', {'orders': orders})

@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'store/order_detail.html', {'order': order})
