from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'cooking_level', 'monthly_budget', 'created_at']
    search_fields = ['user__username', 'user__email']
