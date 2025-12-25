from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('token/', obtain_auth_token, name='api_token_auth'),
    path('products/', include('products.api.urls')),
    path('users/', include('users.api.urls')),
    path('orders/', include('orders.api.urls')),
]