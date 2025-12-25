from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Product, Category
from .forms import ProductForm
from .mixins import StaffRequiredMixin


# =================== ФУНКЦИОНАЛЬНЫЕ VIEWS ===================

def product_list(request, category_slug=None):
    """Список товаров с пагинацией и фильтрацией"""
    category = None
    categories = Category.objects.all()

    # Начальный queryset
    products = Product.objects.filter(is_available=True)

    # Если выбрана категория
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    # Фильтры из GET запроса
    # Поиск по названию
    if 'name' in request.GET and request.GET['name']:
        products = products.filter(name__icontains=request.GET['name'])

    # Фильтр по цене
    if 'min_price' in request.GET and request.GET['min_price']:
        products = products.filter(price__gte=request.GET['min_price'])
    if 'max_price' in request.GET and request.GET['max_price']:
        products = products.filter(price__lte=request.GET['max_price'])

    # Фильтр по категории
    if 'category' in request.GET and request.GET['category']:
        products = products.filter(category_id=request.GET['category'])

    # Фильтр по наличию
    if 'is_available' in request.GET and request.GET['is_available'] == 'true':
        products = products.filter(is_available=True)

    # Сортировка
    sort_by = request.GET.get('sort', '-created_at')
    if sort_by in ['price', '-price', 'name', '-name', '-created_at', 'created_at']:
        products = products.order_by(sort_by)
    else:
        products = products.order_by('-created_at')

    # Пагинация
    paginator = Paginator(products, 9)
    page_number = request.GET.get('page', 1)

    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    return render(request, 'products/product_list.html', {
        'category': category,
        'categories': categories,
        'products': page_obj,
        'page_obj': page_obj,
    })


def product_detail(request, id, slug):
    """Детали товара"""
    product = get_object_or_404(Product, id=id, slug=slug, is_available=True)
    similar_products = Product.objects.filter(
        category=product.category,
        is_available=True
    ).exclude(id=product.id)[:3]

    return render(request, 'products/product_detail.html', {
        'product': product,
        'similar_products': similar_products,
    })


@login_required
def product_create(request):
    """Создание товара - заглушка"""
    return render(request, 'products/product_form.html', {
        'message': 'Функция создания товара будет добавлена позже'
    })


@login_required
def product_edit(request, pk):
    """Редактирование товара - заглушка"""
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_form.html', {
        'product': product,
        'message': 'Функция редактирования товара будет добавлена позже'
    })


@login_required
def product_delete(request, pk):
    """Удаление товара - заглушка"""
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_confirm_delete.html', {
        'product': product,
        'message': 'Функция удаления товара будет добавлена позже'
    })


# =================== КЛАССОВЫЕ VIEWS ===================

class ProductCreateClassView(StaffRequiredMixin, CreateView):
    """Создание товара (классовый view)"""
    model = Product
    form_class = ProductForm
    template_name = 'products/product_form_class.html'
    success_url = reverse_lazy('products:product_list')


class ProductUpdateClassView(StaffRequiredMixin, UpdateView):
    """Редактирование товара (классовый view)"""
    model = Product
    form_class = ProductForm
    template_name = 'products/product_form_class.html'
    success_url = reverse_lazy('products:product_list')


class ProductDeleteClassView(StaffRequiredMixin, DeleteView):
    """Удаление товара (классовый view)"""
    model = Product
    template_name = 'products/product_confirm_delete_class.html'
    success_url = reverse_lazy('products:product_list')