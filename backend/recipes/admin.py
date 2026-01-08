from django.contrib import admin
from .models import Recipe, Conversation, KitchenInventory


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'cooking_time', 'budget', 'is_saved', 'created_at']
    list_filter = ['is_saved', 'budget', 'difficulty']
    search_fields = ['title', 'description', 'user__username']


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'created_at']
    search_fields = ['title', 'prompt', 'user__username']


@admin.register(KitchenInventory)
class KitchenInventoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'quantity', 'expiry_date', 'status']
    list_filter = ['category']
    search_fields = ['name', 'user__username']
