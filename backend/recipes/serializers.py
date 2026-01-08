from rest_framework import serializers
from .models import Recipe, Conversation, KitchenInventory


class RecipeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recipe
        fields = ['id', 'title', 'description', 'ingredients', 'instructions',
                  'cooking_time', 'servings', 'budget', 'difficulty', 'cuisine_type',
                  'dietary_tags', 'image_url', 'is_saved', 'rating', 'created_at']
        read_only_fields = ['id', 'created_at']


class ConversationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conversation
        fields = ['id', 'prompt', 'recipe', 'title', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']


class KitchenInventorySerializer(serializers.ModelSerializer):
    class Meta:
        model = KitchenInventory
        fields = ['id', 'name', 'quantity', 'unit', 'expiry_date', 'status',
                  'category', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
