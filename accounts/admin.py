from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):

    model = User

    list_display = (
        'username',
        'email',
        'role',
        'is_verified_seller',
        'is_staff',
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            'Additional Info',
            {
                'fields': (
                    'role',
                    'profile_image',
                    'bio',
                    'phone',
                    'country',
                    'is_verified_seller',
                )
            },
        ),
    )


admin.site.register(User, CustomUserAdmin)