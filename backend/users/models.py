from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    """Extended user profile for recipe preferences and stats"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    
    # Preferences
    cooking_level = models.CharField(max_length=50, default='Home cook')
    dietary_preference = models.CharField(max_length=100, blank=True)
    cuisine_preference = models.CharField(max_length=100, blank=True)
    
    # Constraints
    monthly_budget = models.DecimalField(max_digits=10, decimal_places=2, default=150.00)
    average_cooking_time = models.IntegerField(default=30, help_text='Preferred cooking time in minutes')
    
    # Stats
    recipe_count = models.IntegerField(default=0)
    saved_count = models.IntegerField(default=0)
    
    # Additional info
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    allergies = models.TextField(blank=True, help_text='Comma-separated allergies')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    class Meta:
        db_table = 'user_profiles'


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Automatically create profile when user is created"""
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Save profile when user is saved"""
    instance.profile.save()
