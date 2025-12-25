from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404
from .models import Product


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Миксин для доступа только сотрудникам"""

    def test_func(self):
        return self.request.user.is_staff

    def handle_no_permission(self):
        from django.shortcuts import redirect
        return redirect('products:product_list')


class ProductOwnerMixin(UserPassesTestMixin):
    """Миксин для проверки владельца товара (если добавим поле owner)"""

    def test_func(self):
        product = get_object_or_404(Product, pk=self.kwargs['pk'])
        return self.request.user == product.owner

    def handle_no_permission(self):
        from django.shortcuts import redirect
        return redirect('products:product_list')