# ✅ Setup Complete - AI Recipe Generator

## What Was Done

### 1. Model Files Integrated ✅
- Copied DistilBERT classifier from `best_distilbert_model/` → `distilbert-classifier/`
- Copied Flan-T5 checkpoint from `flan-t5-base-model/checkpoint-5703/` → `flan-t5-checkpoint/`
- Both models detected and ready to load

### 2. Dependencies Installed ✅
All required packages installed in the virtual environment:
- `transformers 4.35.2` - Hugging Face library
- `torch 2.1.1` - PyTorch (CPU version)
- `numpy 1.26.4` - Compatible version (downgraded from 2.x)
- `protobuf 6.33.1` - Required for T5 tokenizer
- `sentencepiece 0.1.99` - T5 tokenizer
- `accelerate 0.25.0` - Model acceleration
- `safetensors 0.7.0` - Model weights format
- Plus all Django dependencies

### 3. AI Integration Complete ✅
- Created `backend/recipes/ai_service.py` with complete model service
- Updated `backend/recipes/views.py` to use real AI instead of mock data
- Implemented lazy loading - models load on first recipe generation request
- Added error handling and fallback logic

### 4. Server Running ✅
Django development server running at: **http://127.0.0.1:8000/**

## How to Use

### Starting the Server
```batch
cd "D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\backend"
"D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/.venv/Scripts/python.exe" manage.py runserver
```

Or with activation:
```batch
cd "D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc"
.venv\Scripts\activate.bat
cd backend
python manage.py runserver
```

### Accessing the App
1. Open browser: `http://localhost:8000` or `http://127.0.0.1:8000`
2. Login with your account
3. Type a recipe prompt in the chat interface
4. Click generate

### First Recipe Generation
- **First request will be slow** (~30-60 seconds) as models load into memory
- You'll see in server terminal: `🔥 Loading AI models (first request)...`
- After first load: `✅ AI Models loaded successfully!`
- Subsequent requests will be much faster (models stay in memory)

## Model Details

### DistilBERT Classifier
- **Location**: `model/distilbert-classifier/`
- **Purpose**: Classifies prompts into 7 categories
- **Categories**:
  1. `[INGREDIENTS]` - Ingredient-focused queries
  2. `[FLAVOR]` - Flavor/taste queries
  3. `[RECIPE TITLE]` - Specific recipe requests
  4. `[GENERAL QUESTION]` - Food-related questions
  5. `[APPROVAL]` - Positive feedback
  6. `[REJECTION]` - Negative feedback
  7. `[UNRELATED INPUT]` - Non-food topics

### Flan-T5 Generator
- **Location**: `model/flan-t5-checkpoint/`
- **Purpose**: Generates recipe text based on classified prompt
- **Generation Parameters**:
  - `max_length=500`
  - `num_beams=5`
  - `temperature=0.8`
  - `top_k=50`
  - `top_p=0.9`
  - `repetition_penalty=1.3`

## Example Prompts to Try

### Recipe Generation
- "Make me a pasta recipe with chicken"
- "Give me a healthy breakfast recipe"
- "I want something spicy with vegetables"
- "Quick dinner recipe under 30 minutes"

### Ingredient-Based
- "What can I make with eggs and cheese?"
- "Recipe using tomatoes and basil"

### Flavor-Based
- "I want something sweet and tangy"
- "Give me a spicy Asian dish"

## Troubleshooting

### Server Won't Start
```batch
# Ensure virtual environment is activated
cd "D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc"
.venv\Scripts\activate.bat

# Check Python version (should be 3.11.9)
python --version

# Reinstall requirements if needed
cd backend
pip install -r requirements.txt
```

### Models Not Loading
Check server terminal for error messages when generating first recipe. Common issues:
- Missing model files → Run `python verify_setup.py`
- Out of memory → Close other applications (models need ~4-6GB RAM)
- Wrong paths → Check `backend/recipes/ai_service.py` lines 35-45

### Slow Generation
- **First request**: 30-60 seconds (model loading)
- **Subsequent requests**: 5-15 seconds (actual generation)
- CPU-only inference is slower than GPU
- Consider upgrading to GPU-enabled PyTorch for faster inference

## File Structure

```
ProjectSrc/
├── model/
│   ├── distilbert-classifier/        ✅ 7 files (config, weights, tokenizer)
│   │   ├── config.json
│   │   ├── model.safetensors
│   │   ├── vocab.txt
│   │   └── ...
│   └── flan-t5-checkpoint/           ✅ 13 files (config, weights, tokenizer)
│       ├── config.json
│       ├── model.safetensors
│       ├── spiece.model
│       └── ...
├── backend/
│   ├── recipes/
│   │   ├── ai_service.py             ✅ AI model service
│   │   ├── views.py                  ✅ Updated with AI integration
│   │   └── apps.py                   ✅ Lazy loading enabled
│   └── requirements.txt              ✅ All dependencies listed
└── .venv/                            ✅ Virtual environment with packages
```

## Performance Tips

1. **Keep server running** - Models stay loaded in memory between requests
2. **First generation** - Wait patiently for initial model load
3. **Memory** - Ensure 8GB+ RAM available for smooth operation
4. **GPU** - For faster inference, install CUDA-enabled PyTorch

## Next Steps

### Optional Improvements
1. Enable auto-loading (uncomment code in `backend/recipes/apps.py`) if you prefer models loaded at startup
2. Tune generation parameters in `ai_service.py` for different creativity levels
3. Improve recipe parsing in `parse_recipe_output()` method
4. Add caching for frequently requested recipes

### Usage
1. Open http://localhost:8000
2. Login and start generating recipes
3. Save your favorites
4. Track your recipe history

## Support

### Check Model Status
```batch
python verify_setup.py
```

### Check Installed Packages
```batch
python -m pip list
```

### Django Admin
- URL: http://localhost:8000/admin
- Login with superuser credentials
- Manage users, recipes, conversations

## Success! 🎉

Your AI-powered recipe generator is now fully functional with:
- ✅ Fine-tuned Flan-T5 model for recipe generation
- ✅ DistilBERT classifier for intelligent prompt categorization
- ✅ All dependencies installed and compatible
- ✅ Django server running
- ✅ Frontend ready to use

**Just open http://localhost:8000 and start generating recipes!**
