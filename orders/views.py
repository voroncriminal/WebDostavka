from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from cart.models import Cart, CartItem


@login_required
def order_create(request):
    """Создание нового заказа"""
    cart = get_object_or_404(Cart, user=request.user)
    cart_items = cart.items.all()

    if request.method == 'POST':
        # Здесь будет логика создания заказа из формы
        # Пока просто редирект
        return render(request, 'orders/order_created.html')

    return render(request, 'orders/order_create.html', {
        'cart': cart,
        'cart_items': cart_items,
    })


def admin_order_detail(request, order_id):
    """Детали заказа для администратора"""
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'orders/admin/order_detail.html', {'order': order})


def admin_order_pdf(request, order_id):
    """Генерация PDF для заказа"""
    order = get_object_or_404(Order, id=order_id)
    # Пока просто заглушка
    return render(request, 'orders/admin/order_pdf.html', {'order': order})