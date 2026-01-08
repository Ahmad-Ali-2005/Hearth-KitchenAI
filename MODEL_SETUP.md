# AI Model Setup Guide

## Overview
This application uses two fine-tuned AI models for recipe generation:
1. **Flan-T5 Base** - Generates recipe text based on prompts
2. **DistilBERT** - Classifies prompts into 7 categories

## Model Categories
The classifier categorizes prompts into:
- `[INGREDIENTS]` - Queries about ingredients
- `[FLAVOR]` - Queries about flavors/taste
- `[RECIPE TITLE]` - Queries about specific recipes
- `[APPROVAL]` - Positive feedback/acknowledgment
- `[REJECTION]` - Negative feedback/decline
- `[GENERAL QUESTION]` - General food-related questions
- `[UNRELATED INPUT]` - Non-food related input

## Installation Steps

### 1. Install Python Dependencies
```bash
cd backend
pip install -r requirements.txt
```

This will install:
- `transformers==4.35.2` - Hugging Face transformers library
- `torch==2.1.1` - PyTorch for model inference
- `sentencepiece==0.1.99` - Tokenizer dependency
- `accelerate==0.25.0` - Model acceleration library

### 2. Download/Prepare Your Models

You need to copy your fine-tuned models from Google Drive to your local machine.

**Current Google Drive paths (from your modelCode.py):**
- Flan-T5: `/content/drive/My Drive/results/checkpoint-5703`
- DistilBERT: `/content/drive/MyDrive/best_distilbert_model`

**Recommended local structure:**
```
ProjectSrc/
├── model/
│   ├── flan-t5-checkpoint/
│   │   ├── config.json
│   │   ├── pytorch_model.bin
│   │   ├── tokenizer_config.json
│   │   ├── special_tokens_map.json
│   │   └── ... (other model files)
│   └── distilbert-classifier/
│       ├── config.json
│       ├── pytorch_model.bin
│       ├── tokenizer_config.json
│       └── ... (other model files)
```

### 3. Update Model Paths

Open `backend/recipes/ai_service.py` and update the paths if your models are in a different location:

```python
def load_models(self, t5_path=None, distilbert_path=None):
    if t5_path is None:
        # Update this to your actual path
        t5_path = "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/model/flan-t5-checkpoint"
    
    if distilbert_path is None:
        # Update this to your actual path
        distilbert_path = "D:/Work/Sem 3/Artificial Intelligence/Project/ProjectSrc/model/distilbert-classifier"
```

### 4. Test Model Loading

Start the Django server:
```bash
cd backend
python manage.py runserver
```

Watch for the initialization messages:
```
============================================================
🔥 HEARTH - Initializing AI Models...
============================================================
Loading Flan-T5 model from: ...
Loading DistilBERT classifier from: ...
✅ AI Models loaded successfully!
   Recipe generation is ready!
============================================================
```

## Troubleshooting

### Models Not Loading
If you see `⚠️ AI Models not loaded`, check:

1. **Model files exist**: Verify the model directories contain all necessary files
2. **Correct paths**: Ensure paths in `ai_service.py` match your actual file locations
3. **Dependencies installed**: Run `pip install -r requirements.txt` again
4. **Sufficient memory**: Ensure your system has enough RAM (recommended 8GB+)

### Error Messages

**"No module named 'transformers'"**
```bash
pip install transformers torch sentencepiece accelerate
```

**"Cannot find model files"**
- Check the paths in `ai_service.py`
- Ensure model files are extracted from zip archives
- Verify file permissions

**"Out of memory"**
- Close other applications
- Consider using smaller batch sizes
- Try loading on CPU instead of GPU

### Manual Model Loading

If auto-loading fails, you can manually trigger model loading:

```python
# In Django shell
python manage.py shell

from recipes.ai_service import get_recipe_generator

ai_service = get_recipe_generator()
ai_service.load_models(
    t5_path="path/to/your/flan-t5",
    distilbert_path="path/to/your/distilbert"
)
```

## Testing Recipe Generation

### Via API
```bash
curl -X POST http://localhost:8000/api/recipes/generate/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Make me a pasta recipe with chicken"}'
```

### Via Frontend
1. Login to the application
2. Enter a prompt in the chat interface
3. Click "Generate Recipe"
4. Check browser console for detailed logs

## Model Customization

### Adjust Generation Parameters

Edit `ai_service.py` in the `generate_recipe()` method:

```python
output_ids = self.model_t5.generate(
    **inputs,
    max_length=500,        # Maximum output length
    num_beams=5,          # Beam search size
    temperature=0.8,      # Creativity (lower = more deterministic)
    top_k=50,             # Top-k sampling
    top_p=0.9,            # Nucleus sampling
    repetition_penalty=1.3,  # Prevent repetition
    no_repeat_ngram_size=3,  # N-gram blocking
    early_stopping=True
)
```

### Improve Recipe Parsing

The `parse_recipe_output()` method converts raw text to structured recipes. Customize it based on your model's output format:

```python
def parse_recipe_output(self, generated_text):
    # Add your custom parsing logic here
    # Example: regex patterns, keyword detection, etc.
    pass
```

## Performance Optimization

### Use GPU (if available)
Models will automatically use CUDA if available. Check with:
```python
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
```

### Model Quantization
For faster inference with less memory:
```python
# Add to ai_service.py
from transformers import AutoModelForSeq2SeqLM
model = AutoModelForSeq2SeqLM.from_pretrained(
    path,
    load_in_8bit=True  # 8-bit quantization
)
```

### Caching
Models are loaded once when server starts and cached in memory for subsequent requests.

## File Structure

```
backend/recipes/
├── ai_service.py          # AI model service (MAIN FILE)
├── apps.py                # Auto-loads models on startup
├── views.py               # Uses AI service for recipe generation
└── models.py              # Database models for recipes
```

## Next Steps

1. ✅ Install dependencies
2. ✅ Copy model files to local directory
3. ✅ Update paths in `ai_service.py`
4. ✅ Start server and verify model loading
5. ✅ Test recipe generation
6. 🔄 Customize parsing logic if needed
7. 🔄 Fine-tune generation parameters
