from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    # Поля, которые будут отображаться в списке пользователей
    list_display = ['username', 'email', 'first_name', 'last_name', 'phone', 'is_staff']

    # Поля для поиска
    search_fields = ['username', 'email', 'first_name', 'last_name', 'phone']

    # Поля для фильтрации
    list_filter = ['is_staff', 'is_superuser', 'is_active', 'groups']

    # Группировка полей в форме редактирования
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Персональная информация',
         {'fields': ('first_name', 'last_name', 'email', 'phone', 'address', 'avatar', 'birth_date')}),
        ('Права доступа', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Важные даты', {'fields': ('last_login', 'date_joined')}),
    )

    # Поля при создании нового пользователя
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2'),
        }),
    )

    ordering = ['username']