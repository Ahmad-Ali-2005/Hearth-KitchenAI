"""
AI Model Service for Recipe Generation
Integrates fine-tuned Flan-T5 and DistilBERT classifier
"""
import os
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, AutoModelForSequenceClassification, pipeline
import torch

class RecipeGeneratorService:
    """Service class to handle AI model loading and inference"""
    
    def __init__(self):
        self.model_t5 = None
        self.tokenizer_t5 = None
        self.model_distilbert = None
        self.tokenizer_distilbert = None
        self.text_classifier = None
        self.is_loaded = False
        
        # Label mapping for classifier
        self.labels = {
            "LABEL_0": "[UNRELATED INPUT]",
            "LABEL_1": "[INGREDIENTS]",
            "LABEL_2": "[FLAVOR]",
            "LABEL_3": "[RECIPE TITLE]",
            "LABEL_4": "[APPROVAL]",
            "LABEL_5": "[REJECTION]",
            "LABEL_6": "[GENERAL QUESTION]",
        }
    
    def load_models(self, t5_path=None, distilbert_path=None):
        """
        Load the fine-tuned models from disk
        
        Args:
            t5_path: Path to fine-tuned Flan-T5 model
            distilbert_path: Path to fine-tuned DistilBERT classifier
        """
        if self.is_loaded:
            print("Models already loaded")
            return
        
        try:
            # Default paths - update these to your local model paths
            if t5_path is None:
                # Update this path to where you store your models on Windows
                t5_path = os.path.join(
                    os.path.dirname(__file__), 
                    '..', '..', 'model', 'flan-t5-checkpoint'
                )
            
            if distilbert_path is None:
                distilbert_path = os.path.join(
                    os.path.dirname(__file__), 
                    '..', '..', 'model', 'distilbert-classifier'
                )
            
            print(f"Loading Flan-T5 model from: {t5_path}")
            self.tokenizer_t5 = AutoTokenizer.from_pretrained(t5_path)
            self.model_t5 = AutoModelForSeq2SeqLM.from_pretrained(t5_path)
            
            print(f"Loading DistilBERT classifier from: {distilbert_path}")
            self.tokenizer_distilbert = AutoTokenizer.from_pretrained(distilbert_path)
            self.model_distilbert = AutoModelForSequenceClassification.from_pretrained(distilbert_path)
            
            # Create text classification pipeline
            self.text_classifier = pipeline(
                "text-classification", 
                model=self.model_distilbert, 
                tokenizer=self.tokenizer_distilbert
            )
            
            self.is_loaded = True
            print("✅ Models loaded successfully!")
            
        except Exception as e:
            print(f"❌ Error loading models: {str(e)}")
            print("Models will not be available for recipe generation")
            self.is_loaded = False
    
    def classify_prompt(self, prompt):
        """
        Classify the user prompt into one of 7 categories
        
        Args:
            prompt: User input text
            
        Returns:
            tuple: (label_tag, confidence_score)
        """
        if not self.is_loaded:
            raise Exception("Models not loaded. Call load_models() first.")
        
        result = self.text_classifier(prompt)
        label = result[0]['label']
        confidence = result[0]['score']
        tag = self.labels.get(label, "[UNRELATED INPUT]")
        
        return tag, confidence
    
    def generate_recipe(self, prompt, max_length=500):
        """
        Generate recipe based on user prompt
        
        Args:
            prompt: User input text
            max_length: Maximum length of generated recipe
            
        Returns:
            dict: Contains generated recipe text, category, and metadata
        """
        if not self.is_loaded:
            raise Exception("Models not loaded. Call load_models() first.")
        
        # Step 1: Classify the prompt
        category_tag, confidence = self.classify_prompt(prompt)
        
        # Step 2: Add category tag to prompt
        tagged_prompt = f"{category_tag} {prompt}"
        
        # Step 3: Tokenize and generate
        inputs = self.tokenizer_t5(tagged_prompt, return_tensors="pt")
        
        output_ids = self.model_t5.generate(
            **inputs,
            max_length=max_length,
            num_beams=5,
            do_sample=True,  # Enable sampling to use temperature and top_p
            temperature=0.8,
            top_k=50,
            top_p=0.9,
            repetition_penalty=1.3,
            no_repeat_ngram_size=3,
            early_stopping=True
        )
        
        output_text = self.tokenizer_t5.decode(output_ids[0], skip_special_tokens=True)
        
        return {
            'generated_text': output_text,
            'category': category_tag,
            'confidence': confidence,
            'original_prompt': prompt
        }
    
    def parse_recipe_output(self, generated_text):
        """
        Parse the generated text into structured recipe format
        
        Args:
            generated_text: Raw output from model
            
        Returns:
            dict: Structured recipe with title, ingredients, instructions, etc.
        """
        # This is a basic parser - adjust based on your model's output format
        lines = generated_text.strip().split('\n')
        
        recipe = {
            'title': 'Generated Recipe',
            'ingredients': [],
            'instructions': [],
            'cooking_time': 30,
            'servings': '2-4',
            'budget': 'Medium',
            'difficulty': 'Intermediate'
        }
        
        current_section = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Detect sections
            line_lower = line.lower()
            if 'ingredient' in line_lower:
                current_section = 'ingredients'
                continue
            elif 'instruction' in line_lower or 'step' in line_lower or 'direction' in line_lower:
                current_section = 'instructions'
                continue
            elif 'title' in line_lower or 'recipe:' in line_lower:
                current_section = 'title'
                continue
            
            # Add content to appropriate section
            if current_section == 'ingredients':
                # Remove bullet points, numbers, dashes
                cleaned = line.lstrip('•-*123456789. ')
                if cleaned:
                    recipe['ingredients'].append(cleaned)
            elif current_section == 'instructions':
                cleaned = line.lstrip('•-*123456789. ')
                if cleaned:
                    recipe['instructions'].append(cleaned)
            elif current_section == 'title':
                recipe['title'] = line
            else:
                # First line might be the title
                if not recipe['title'] or recipe['title'] == 'Generated Recipe':
                    recipe['title'] = line
        
        # If parsing didn't find structured data, put everything in instructions
        if not recipe['ingredients'] and not recipe['instructions']:
            recipe['instructions'] = [generated_text]
        
        return recipe


# Global singleton instance
_recipe_generator = None

def get_recipe_generator():
    """Get or create the global RecipeGeneratorService instance"""
    global _recipe_generator
    if _recipe_generator is None:
        _recipe_generator = RecipeGeneratorService()
    return _recipe_generator
