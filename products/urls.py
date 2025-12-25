from django.urls import path
from . import views
from .views import ProductCreateClassView, ProductUpdateClassView, ProductDeleteClassView

app_name = 'products'

urlpatterns = [
    # Функциональные views (основные)
    path('', views.product_list, name='product_list'),
    path('<slug:category_slug>/', views.product_list, name='product_list_by_category'),
    path('<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),

    # Функциональные views (заглушки)
    path('create/', views.product_create, name='product_create'),
    path('<int:pk>/edit/', views.product_edit, name='product_edit'),
    path('<int:pk>/delete/', views.product_delete, name='product_delete'),

    # Классовые views с миксинами
    path('create/class/', ProductCreateClassView.as_view(), name='product_create_class'),
    path('<int:pk>/edit/class/', ProductUpdateClassView.as_view(), name='product_edit_class'),
    path('<int:pk>/delete/class/', ProductDeleteClassView.as_view(), name='product_delete_class'),
]