from django.apps import AppConfig


class RecipesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'recipes'

    def ready(self):
        """
        Load AI models when Django application starts
        This runs once when the server starts
        """
        import os
        
        # Disabled auto-loading for faster startup - models load on first request
        # To enable auto-loading, uncomment the code below
        pass
        
        # # Only load models if not in migration or other management commands
        # if os.environ.get('RUN_MAIN') == 'true' or os.environ.get('WERKZEUG_RUN_MAIN') == 'true':
        #     try:
        #         from .ai_service import get_recipe_generator
        #         
        #         print("\n" + "="*60)
        #         print("🔥 HEARTH - Initializing AI Models...")
        #         print("="*60)
        #         
        #         # Get the service instance
        #         ai_service = get_recipe_generator()
        #         
        #         # Try to load models - will use default paths or fail gracefully
        #         ai_service.load_models()
        #         
        #         if ai_service.is_loaded:
        #             print("✅ AI Models loaded successfully!")
        #             print("   Recipe generation is ready!")
        #         else:
        #             print("⚠️  AI Models not loaded")
        #             print("   Please update model paths in ai_service.py")
        #             print("   The app will continue to work but recipe generation will show errors.")
        #         
        #         print("="*60 + "\n")
        #         
        #     except Exception as e:
        #         print(f"\n⚠️  Warning: Could not load AI models: {str(e)}")
        #         print("   The server will continue to run but AI features may not work.")
        #         print("   Please check:")
        #         print("   1. Model files are in the correct location")
        #         print("   2. Dependencies are installed (pip install -r requirements.txt)")
        #         print("   3. Model paths in ai_service.py are correct\n")
