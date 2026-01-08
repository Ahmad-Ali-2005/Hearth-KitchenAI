from django.urls import path
from .views import (
    generate_recipe, save_recipe, get_saved_recipes,
    conversation_list, KitchenInventoryViewSet, KitchenInventoryDetailView
)

urlpatterns = [
    path('recipes/generate/', generate_recipe, name='generate_recipe'),
    path('recipes/save/', save_recipe, name='save_recipe'),
    path('recipes/saved/', get_saved_recipes, name='saved_recipes'),
    path('conversations/', conversation_list, name='conversations'),
    path('kitchen/inventory/', KitchenInventoryViewSet.as_view(), name='inventory_list'),
    path('kitchen/inventory/<int:pk>/', KitchenInventoryDetailView.as_view(), name='inventory_detail'),
]
