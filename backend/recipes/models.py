from django.db import models
from django.contrib.auth.models import User


class Recipe(models.Model):
    """Generated or saved recipes"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recipes')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    
    # Recipe details
    ingredients = models.JSONField(default=list)
    instructions = models.JSONField(default=list)
    cooking_time = models.IntegerField(help_text='Cooking time in minutes')
    servings = models.CharField(max_length=20, default='2-4')
    budget = models.CharField(max_length=50, default='Medium')
    difficulty = models.CharField(max_length=50, default='Intermediate')
    
    # Metadata
    cuisine_type = models.CharField(max_length=100, blank=True)
    dietary_tags = models.JSONField(default=list, blank=True)
    image_url = models.URLField(blank=True, null=True)
    
    # User interaction
    is_saved = models.BooleanField(default=False)
    rating = models.IntegerField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        db_table = 'recipes'
        ordering = ['-created_at']


class Conversation(models.Model):
    """Conversation history for prompts and responses"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='conversations')
    prompt = models.TextField()
    recipe = models.ForeignKey(Recipe, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Quick summary for UI
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=500, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.title}"
    
    class Meta:
        db_table = 'conversations'
        ordering = ['-created_at']


class KitchenInventory(models.Model):
    """User's kitchen inventory tracking"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inventory')
    name = models.CharField(max_length=100)
    quantity = models.CharField(max_length=50, blank=True)
    unit = models.CharField(max_length=20, blank=True)
    
    # Status tracking
    expiry_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=100, blank=True)
    
    # Categorization
    category = models.CharField(max_length=50, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - {self.user.username}"
    
    class Meta:
        db_table = 'kitchen_inventory'
        ordering = ['name']
