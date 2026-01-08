from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Recipe, Conversation, KitchenInventory
from .serializers import RecipeSerializer, ConversationSerializer, KitchenInventorySerializer
from .ai_service import get_recipe_generator
import traceback


def generate_recipe_from_prompt(prompt, user):
    """
    Generate a recipe using the fine-tuned Flan-T5 and DistilBERT models
    """
    try:
        # Get the AI service instance
        ai_service = get_recipe_generator()
        
        # Load models on first request if not already loaded
        if not ai_service.is_loaded:
            print("🔥 Loading AI models (first request)...")
            ai_service.load_models()
            if ai_service.is_loaded:
                print("✅ AI Models loaded successfully!")
            else:
                raise Exception("Failed to load AI models")
        
        # Generate recipe using the AI model
        result = ai_service.generate_recipe(prompt)
        
        # Parse the generated text into structured format
        parsed_recipe = ai_service.parse_recipe_output(result['generated_text'])
        
        # Handle different category types
        category = result['category']
        
        # For non-recipe categories, adjust the output
        if '[UNRELATED INPUT]' in category or '[REJECTION]' in category:
            recipe_data = {
                'title': 'Unable to Generate Recipe',
                'description': 'The input does not seem to be related to food or recipes. Please try a different prompt.',
                'ingredients': [],
                'instructions': [result['generated_text']],
                'cooking_time': 0,
                'servings': '0',
                'budget': 'Low',
                'difficulty': 'Beginner',
                'cuisine_type': 'Other'
            }
        elif '[GENERAL QUESTION]' in category:
            recipe_data = {
                'title': 'General Food Question',
                'description': prompt[:200],
                'ingredients': [],
                'instructions': [result['generated_text']],
                'cooking_time': 0,
                'servings': '0',
                'budget': 'Low',
                'difficulty': 'Beginner',
                'cuisine_type': 'Other'
            }
        elif '[APPROVAL]' in category:
            recipe_data = {
                'title': 'Acknowledged',
                'description': prompt[:200],
                'ingredients': [],
                'instructions': [result['generated_text']],
                'cooking_time': 0,
                'servings': '0',
                'budget': 'Low',
                'difficulty': 'Beginner',
                'cuisine_type': 'Other'
            }
        else:
            # For recipe-related categories, use the parsed recipe
            recipe_data = {
                'title': parsed_recipe.get('title', 'Generated Recipe')[:200],  # Truncate to 200 chars
                'description': f"Recipe generated from prompt: {prompt[:100]}...",
                'ingredients': parsed_recipe.get('ingredients', []),
                'instructions': parsed_recipe.get('instructions', []),
                'cooking_time': parsed_recipe.get('cooking_time', 30),
                'servings': parsed_recipe.get('servings', '2-4'),
                'budget': parsed_recipe.get('budget', 'Medium'),
                'difficulty': parsed_recipe.get('difficulty', 'Intermediate'),
                'cuisine_type': parsed_recipe.get('cuisine_type', 'International')[:100]  # Truncate cuisine
            }
        
        # Create recipe object in database
        recipe = Recipe.objects.create(
            user=user,
            **recipe_data
        )
        
        return recipe
        
    except Exception as e:
        print("="*60)
        print(f"❌ ERROR generating recipe: {str(e)}")
        print("="*60)
        traceback.print_exc()
        print("="*60)
        # Fallback to a simple response if model fails
        recipe = Recipe.objects.create(
            user=user,
            title='Recipe Generation Error',
            description=f'Error: {str(e)}',
            ingredients=['Unable to generate recipe'],
            instructions=['The AI model encountered an error. Please try again or check the server logs.'],
            cooking_time=0,
            servings='0',
            budget='Low',
            difficulty='Beginner',
            cuisine_type='Other'
        )
        return recipe


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def generate_recipe(request):
    """Generate a recipe based on user prompt"""
    prompt = request.data.get('prompt', '')
    
    if not prompt:
        return Response(
            {'detail': 'Prompt is required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        # Generate recipe (mock implementation)
        recipe = generate_recipe_from_prompt(prompt, request.user)
        
        # Create conversation entry
        conversation = Conversation.objects.create(
            user=request.user,
            prompt=prompt,
            recipe=recipe,
            title=recipe.title,
            description=prompt[:100]
        )
        
        # Update user stats
        profile = request.user.profile
        profile.recipe_count += 1
        profile.save()
        
        return Response(RecipeSerializer(recipe).data, status=status.HTTP_201_CREATED)
    
    except Exception as e:
        return Response(
            {'detail': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def save_recipe(request):
    """Save a recipe to favorites"""
    recipe_id = request.data.get('recipe_id')
    title = request.data.get('title', '')
    
    try:
        if recipe_id:
            recipe = Recipe.objects.get(id=recipe_id, user=request.user)
            recipe.is_saved = True
            recipe.save()
        else:
            # Create a new saved recipe from title
            recipe = Recipe.objects.create(
                user=request.user,
                title=title,
                is_saved=True
            )
        
        # Update user stats
        profile = request.user.profile
        profile.saved_count += 1
        profile.save()
        
        return Response({'detail': 'Recipe saved successfully'})
    
    except Recipe.DoesNotExist:
        return Response(
            {'detail': 'Recipe not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {'detail': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_saved_recipes(request):
    """Get user's saved recipes"""
    recipes = Recipe.objects.filter(user=request.user, is_saved=True)
    serializer = RecipeSerializer(recipes, many=True)
    return Response(serializer.data)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def conversation_list(request):
    """Get or create conversations"""
    if request.method == 'GET':
        conversations = Conversation.objects.filter(user=request.user)[:10]
        serializer = ConversationSerializer(conversations, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = ConversationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class KitchenInventoryViewSet(generics.ListCreateAPIView):
    """List or create inventory items"""
    serializer_class = KitchenInventorySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return KitchenInventory.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class KitchenInventoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete inventory item"""
    serializer_class = KitchenInventorySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return KitchenInventory.objects.filter(user=self.request.user)
