# Quick Model Setup Instructions

## 📍 Where to Place Your Model Files

### Step 1: Create Model Directories
Create these folders in your project:

```
D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\model\
├── flan-t5-checkpoint\
└── distilbert-classifier\
```

### Step 2: Copy Model Files from Google Drive

**From Google Drive:**
- Flan-T5: `/content/drive/My Drive/results/checkpoint-5703`
- DistilBERT: `/content/drive/MyDrive/best_distilbert_model`

**To Local Windows:**
1. Download the checkpoint-5703 folder → Rename to `flan-t5-checkpoint`
2. Download the best_distilbert_model folder → Rename to `distilbert-classifier`
3. Place both folders inside `D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\model\`

### Step 3: Verify File Structure

Each model folder should contain:
- `config.json`
- `pytorch_model.bin` (or `model.safetensors`)
- `tokenizer_config.json`
- `special_tokens_map.json`
- `vocab.txt` or `spiece.model`

## 🚀 Quick Start

Once model files are in place:

```bash
# Navigate to backend
cd "D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\backend"

# Start Django server
python manage.py runserver
```

Look for this message:
```
============================================================
🔥 HEARTH - Initializing AI Models...
============================================================
✅ AI Models loaded successfully!
   Recipe generation is ready!
============================================================
```

## ⚙️ If Models Don't Auto-Load

Edit `backend\recipes\ai_service.py` lines 35-45 to point to your exact paths:

```python
if t5_path is None:
    t5_path = r"D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\model\flan-t5-checkpoint"

if distilbert_path is None:
    distilbert_path = r"D:\Work\Sem 3\Artificial Intelligence\Project\ProjectSrc\model\distilbert-classifier"
```

## 🧪 Test Recipe Generation

Login to http://localhost:8000 and try these prompts:
- "Make me a pasta recipe with chicken"
- "What ingredients do I need for tacos?"
- "Give me a healthy breakfast recipe"

## 📝 Current Status

✅ Dependencies installed (transformers, torch, etc.)
✅ AI service code created
✅ Django integration complete
⏳ **Next: Place model files in the directories above**
